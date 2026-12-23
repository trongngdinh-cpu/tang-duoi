"""API: xác thực, trần chi phí, một phiên chỉ trả lời một câu tại một thời điểm, stream SSE."""
import json
from dataclasses import dataclass

from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field

from .kho import Kho, cat, uoc
from .model import LoiModel, Xong

HE_THONG = "Bạn là trợ lý học tập. Đừng đưa đáp án ngay: hỏi một câu gợi ý trước. Không chắc thì nói là không chắc."


@dataclass
class CauHinh:
    khoa: dict[str, str]          # khóa API → tên người dùng
    tran_ngay: float = 0.05       # đô mỗi người mỗi ngày
    gia_vao: float = 1.0          # đô mỗi triệu token
    gia_ra: float = 5.0
    toi_da_ra: int = 800
    toi_da_vao: int = 6000


class Hoi(BaseModel):
    phien: str = Field(pattern=r"^[\w-]{1,40}$")
    cau: str = Field(min_length=1, max_length=4000)


def tao(ch: CauHinh, kho: Kho, goi, hom_nay) -> FastAPI:
    """`goi(he_thong, tin, toi_da)` là async generator phát chữ rồi một Xong. Đưa từ ngoài vào để test được."""
    app, dang = FastAPI(title="Trợ lý học tập"), set()
    tien = lambda vao, ra: (vao * ch.gia_vao + ra * ch.gia_ra) / 1e6

    async def nguoi(authorization: str = Header("")) -> str:
        ten = ch.khoa.get(authorization.removeprefix("Bearer "))
        if ten is None:
            raise HTTPException(401, "khóa không hợp lệ")
        return ten

    @app.get("/song")
    async def song():
        return {"ok": True}

    @app.get("/phien/{phien}")
    async def xem(phien: str, ai: str = Depends(nguoi)):
        return kho.tin(ai, phien)

    @app.post("/chat")
    async def chat(h: Hoi, ai: str = Depends(nguoi)):
        ngay, khoa = hom_nay(), (ai, h.phien)
        tin = cat([*kho.tin(ai, h.phien), {"role": "user", "content": h.cau}], ch.toi_da_vao)
        xau_nhat = tien(sum(uoc(t["content"]) for t in tin) + uoc(HE_THONG), ch.toi_da_ra)
        if kho.da_chi(ai, ngay) + xau_nhat > ch.tran_ngay:
            raise HTTPException(402, "hết ngân sách hôm nay")
        if khoa in dang:
            raise HTTPException(409, "phiên này đang trả lời một câu khác")
        dang.add(khoa)

        async def phat():
            chu, xong = [], None
            try:
                async for m in goi(HE_THONG, tin, ch.toi_da_ra):
                    if isinstance(m, Xong):
                        xong = m
                    else:
                        chu.append(m)
                        yield f"data: {json.dumps({'chu': m}, ensure_ascii=False)}\n\n"
                yield f"data: {json.dumps({'xong': xong.ly_do})}\n\n"
            except LoiModel as e:
                yield f"data: {json.dumps({'loi': 'model đang quá tải, thử lại sau' if e.ma != 400 else 'câu hỏi không gửi được'}, ensure_ascii=False)}\n\n"
            finally:  # chạy cả khi khách đóng trình duyệt giữa chừng: chữ đã sinh ra là tiền đã mất
                dang.discard(khoa)
                dap = "".join(chu)
                vao, ra = (xong.vao, xong.ra) if xong else (sum(uoc(t["content"]) for t in tin) if chu else 0, uoc(dap) if chu else 0)
                kho.them_luot(ai, h.phien, h.cau, dap, ngay, tien(vao, ra))

        return StreamingResponse(phat(), media_type="text/event-stream", headers={"Cache-Control": "no-cache"})

    return app
