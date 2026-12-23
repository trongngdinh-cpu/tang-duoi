"""API. Mỗi request một dòng log, một mã, và không giữ kết nối database trong lúc chờ model."""
import time
import uuid
from collections import Counter
from contextlib import asynccontextmanager

import httpx
import psycopg
import redis.asyncio as redis
from fastapi import Depends, FastAPI, Header, HTTPException, Request, Response
from fastapi.responses import JSONResponse, PlainTextResponse
from psycopg_pool import AsyncConnectionPool, PoolTimeout
from pydantic import BaseModel, Field

from . import model
from .cau_hinh import DB, REDIS
from .chung import KHONG, bam_khoa, ghep, ghi_log, prompt, trich

DEM, VACH = Counter(), (0.05, 0.1, 0.25, 0.5, 1, 2.5, 5, 10)


@asynccontextmanager
async def doi_song(app: FastAPI):
    app.state.ho = AsyncConnectionPool(DB, min_size=2, max_size=10, timeout=3, open=False, kwargs={"autocommit": True}, check=AsyncConnectionPool.check_connection)
    await app.state.ho.open()
    app.state.r = redis.from_url(REDIS, socket_timeout=0.3, socket_connect_timeout=0.3)
    app.state.m = model.client()
    yield
    await app.state.m.aclose(); await app.state.r.aclose(); await app.state.ho.close()


app = FastAPI(title="Hỏi đáp tài liệu", lifespan=doi_song)


@app.middleware("http")
async def do_va_ghi(req: Request, tiep):
    ma, t, ma_loi = req.headers.get("x-request-id", uuid.uuid4().hex)[:64], time.perf_counter(), 500
    try:
        r = await tiep(req)
        ma_loi = r.status_code
        r.headers["x-request-id"] = ma
        return r
    finally:
        s, duong = time.perf_counter() - t, getattr(req.scope.get("route"), "path", "khac")
        DEM["luot", duong, ma_loi] += 1; DEM["tong", duong] += s
        for v in VACH:
            DEM["ngan", duong, v] += s <= v
        if duong not in ("/song", "/metrics"):
            ghi_log("request", ma=ma, duong=duong, method=req.method, ma_loi=ma_loi, ms=round(s * 1000, 1), nguoi=getattr(req.state, "nguoi", None))


@app.exception_handler(psycopg.OperationalError)
@app.exception_handler(PoolTimeout)
async def mat_db(_req, _e):
    return JSONResponse({"detail": "tạm thời không truy cập được dữ liệu"}, 503, {"Retry-After": "2"})


async def nguoi(req: Request, authorization: str = Header("")) -> int:
    async with app.state.ho.connection() as c:
        r = await (await c.execute("SELECT id, gioi_han FROM nguoi WHERE khoa_bam = %s", (bam_khoa(authorization.removeprefix("Bearer ")),))).fetchone()
    if r is None:
        raise HTTPException(401, "khóa không hợp lệ")
    req.state.nguoi = r[0]
    khoa = f"gh:{r[0]}:{int(time.time() // 60)}"
    try:
        n = await app.state.r.incr(khoa)
        if n == 1:
            await app.state.r.expire(khoa, 120)
    except redis.RedisError:
        n = 0  # Redis chết thì thà không giới hạn còn hơn không phục vụ
    if n > r[1]:
        raise HTTPException(429, "quá nhiều lượt trong một phút", {"Retry-After": str(60 - int(time.time() % 60))})
    return r[0]


class TaiLieu(BaseModel):
    ten: str = Field(min_length=1, max_length=200)
    chu: str = Field(min_length=1, max_length=1_000_000)


class Hoi(BaseModel):
    cau: str = Field(min_length=1, max_length=1000)


@app.get("/song")
async def song(): return {"ok": True}


@app.get("/san-sang")
async def san_sang():
    async with app.state.ho.connection() as c:
        await c.execute("SELECT 1")
    return {"ok": True}


@app.get("/metrics", response_class=PlainTextResponse)
async def metrics():
    d = [f'luot_total{{duong="{k[1]}",ma="{k[2]}"}} {v}' for k, v in DEM.items() if k[0] == "luot"]
    for duong in sorted({k[1] for k in DEM if k[0] == "luot"}):
        n = sum(v for k, v in DEM.items() if k[:2] == ("luot", duong))
        d += [f'giay_bucket{{duong="{duong}",le="{v}"}} {DEM["ngan", duong, v]}' for v in VACH] + [f'giay_bucket{{duong="{duong}",le="+Inf"}} {n}', f'giay_sum{{duong="{duong}"}} {DEM["tong", duong]:.6f}', f'giay_count{{duong="{duong}"}} {n}']
    return "\n".join(d) + "\n"


@app.post("/tai-lieu", status_code=202)
async def them(t: TaiLieu, ai: int = Depends(nguoi), idempotency_key: str | None = Header(None, max_length=100)):
    async with app.state.ho.connection() as c, c.transaction():
        r = await (await c.execute("INSERT INTO tai_lieu(nguoi_id, ten, chu, khoa_chong_trung) VALUES (%s, %s, %s, %s) ON CONFLICT DO NOTHING RETURNING id", (ai, t.ten, t.chu, idempotency_key))).fetchone()
        if r is None:
            r = await (await c.execute("SELECT id FROM tai_lieu WHERE nguoi_id = %s AND khoa_chong_trung = %s", (ai, idempotency_key))).fetchone()
        else:
            await c.execute("INSERT INTO viec(tai_lieu_id) VALUES (%s)", r)  # cùng giao dịch: không bao giờ có tài liệu mà thiếu việc
    return {"ma": r[0]}


@app.get("/tai-lieu/{ma}")
async def xem(ma: int, ai: int = Depends(nguoi)):
    async with app.state.ho.connection() as c:
        r = await (await c.execute("SELECT ten, tt, (SELECT count(*) FROM doan WHERE tai_lieu_id = t.id) FROM tai_lieu t WHERE id = %s AND nguoi_id = %s", (ma, ai))).fetchone()
    if r is None:
        raise HTTPException(404, "không có tài liệu này")
    return {"ten": r[0], "tt": r[1], "doan": r[2]}


@app.delete("/tai-lieu/{ma}", status_code=204)
async def xoa(ma: int, ai: int = Depends(nguoi)):
    async with app.state.ho.connection() as c:
        if not (await c.execute("DELETE FROM tai_lieu WHERE id = %s AND nguoi_id = %s", (ma, ai))).rowcount:
            raise HTTPException(404, "không có tài liệu này")
    return Response(status_code=204)


@app.post("/hoi")
async def hoi(h: Hoi, ai: int = Depends(nguoi)):
    try:
        v = (await model.nhung(app.state.m, [h.cau]))[0]
    except httpx.HTTPError:
        v = None  # model nhúng chết thì vẫn tìm được bằng chữ
    async with app.state.ho.connection() as c:
        tu = " or ".join(w for w in "".join(x if x.isalnum() else " " for x in h.cau).split())
        chu = [tuple(r) for r in await (await c.execute("SELECT tai_lieu_id, so FROM doan, websearch_to_tsquery('simple', %s) q WHERE nguoi_id = %s AND tim @@ q ORDER BY ts_rank_cd(tim, q) DESC, 1, 2 LIMIT 20", (tu, ai))).fetchall()]
        nghia = []
        if v:
            async with c.transaction():
                await c.execute("SET LOCAL hnsw.iterative_scan = strict_order")  # lọc theo người mà vẫn lấy đủ 20
                nghia = [tuple(r) for r in await (await c.execute("SELECT tai_lieu_id, so FROM doan WHERE nguoi_id = %s ORDER BY v <=> %s::vector LIMIT 20", (ai, v))).fetchall()]
        chon = ghep(chu, nghia)
        dong = {(a, b): x for a, b, x in await (await c.execute("SELECT tai_lieu_id, so, chu FROM doan WHERE nguoi_id = %s AND (tai_lieu_id, so) IN (SELECT * FROM unnest(%s::bigint[], %s::int[]))", (ai, [a for a, _ in chon], [b for _, b in chon]))).fetchall()}
    chon = [x for x in chon if x in dong]
    if not chon:
        return {"chu": KHONG, "nguon": [], "che_do": "du"}
    nguon = [{"ma": a, "so": b, "chu": dong[a, b]} for a, b in chon]  # từ đây trở đi không cầm kết nối nào nữa
    try:
        tl = await model.tra_loi(app.state.m, prompt(h.cau, [x["chu"] for x in nguon]))
    except httpx.HTTPError:
        return {"chu": "Phần trả lời đang tạm nghỉ. Đây là các đoạn gần nhất với câu hỏi.", "nguon": nguon[:3], "che_do": "chi-tim"}
    so = trich(tl, len(nguon))
    return {"chu": tl if so else KHONG, "nguon": [nguon[s - 1] for s in so or []], "che_do": "du"}
