"""Lấy việc từ PostgreSQL bằng SKIP LOCKED. Kết quả và dấu 'xong' vào cùng một giao dịch nên làm lại bao nhiêu lần cũng như một."""
import asyncio
import signal

import psycopg

from .cau_hinh import DB
from .chung import cat, ghi_log
from .model import client, nhung

HAN, TOI_DA, LO = 15, 5, 16
NHAN = f"""UPDATE viec SET han = now() + interval '{HAN} s', lan = lan + 1 WHERE id =
    (SELECT id FROM viec WHERE tt = 'cho' AND han <= now() ORDER BY id LIMIT 1 FOR UPDATE SKIP LOCKED) RETURNING id, tai_lieu_id, lan"""


async def lam(c, m, viec: int, tl: int) -> int:
    r = await (await c.execute("SELECT nguoi_id, chu FROM tai_lieu WHERE id = %s", (tl,))).fetchone()
    if r is None:
        return 0
    ds, vec = cat(r[1]), []
    for i in range(0, len(ds), LO):
        vec += await nhung(m, ds[i:i + LO])
        await c.execute(f"UPDATE viec SET han = now() + interval '{HAN} s' WHERE id = %s", (viec,))  # nhịp tim
    async with c.transaction():
        if not (await c.execute("SELECT 1 FROM tai_lieu WHERE id = %s FOR UPDATE", (tl,))).rowcount:
            return 0  # bị xóa trong lúc đang nhúng
        await c.execute("DELETE FROM doan WHERE tai_lieu_id = %s", (tl,))
        async with c.cursor() as cur:
            await cur.executemany("INSERT INTO doan(tai_lieu_id, so, nguoi_id, chu, v) VALUES (%s, %s, %s, %s, %s)", [(tl, i, r[0], d, v) for i, (d, v) in enumerate(zip(ds, vec))])
        await c.execute("UPDATE tai_lieu SET tt = 'xong' WHERE id = %s", (tl,))
        await c.execute("UPDATE viec SET tt = 'xong' WHERE id = %s", (viec,))
    return len(ds)


async def vong(dung: asyncio.Event, m) -> None:
    async with await psycopg.AsyncConnection.connect(DB, autocommit=True) as c:
        while not dung.is_set():
            v = await (await c.execute(NHAN)).fetchone()
            if v is None:
                try:
                    await asyncio.wait_for(dung.wait(), 0.3)
                except TimeoutError:
                    pass
                continue
            viec, tl, lan = v
            try:
                ghi_log("viec_xong", viec=viec, tai_lieu=tl, lan=lan, doan=await lam(c, m, viec, tl))
            except psycopg.OperationalError:
                raise
            except Exception as e:
                chet = lan >= TOI_DA
                async with c.transaction():
                    await c.execute("UPDATE viec SET tt = %s, loi = %s, han = now() + make_interval(secs => %s) WHERE id = %s", ("chet" if chet else "cho", repr(e)[:300], 2 ** lan, viec))
                    if chet:
                        await c.execute("UPDATE tai_lieu SET tt = 'hong' WHERE id = %s", (tl,))
                ghi_log("viec_hong", viec=viec, lan=lan, loi=type(e).__name__, chet=chet)


async def main() -> None:
    dung = asyncio.Event()
    for s in (signal.SIGTERM, signal.SIGINT):
        asyncio.get_running_loop().add_signal_handler(s, dung.set)
    async with client() as m:
        while not dung.is_set():
            try:
                await vong(dung, m)
            except psycopg.OperationalError as e:  # database khởi động lại: chờ rồi nối lại, đừng chết theo
                ghi_log("mat_db", loi=type(e).__name__)
                await asyncio.sleep(1)
    ghi_log("worker_nghi")


if __name__ == "__main__":
    asyncio.run(main())
