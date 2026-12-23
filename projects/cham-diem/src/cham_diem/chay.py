"""Chạy hệ thống trên mọi ca, nhiều lần, có giới hạn đồng thời và bộ nhớ đệm."""
import asyncio
import hashlib
import json
import time

from .bo import Ca, phien_ban
from .kiem import cham


async def chay(he_thong, ten: str, ds: list[Ca], lan: int = 1, cung_luc: int = 8, kho: dict | None = None, han: float = 60) -> dict:
    """`he_thong(vao, lan)` là hàm async trả về chuỗi. `ten` mô tả phiên bản (prompt, model...) và là một phần khóa cache."""
    sem, kho = asyncio.Semaphore(cung_luc), kho if kho is not None else {}

    async def mot(c: Ca, l: int) -> dict:
        k = hashlib.sha256(json.dumps([ten, c.vao, l], ensure_ascii=False).encode()).hexdigest()
        if k not in kho:
            async with sem:
                t = time.perf_counter()
                try:
                    kho[k] = {"ra": await asyncio.wait_for(he_thong(c.vao, l), han), "ms": round((time.perf_counter() - t) * 1000)}
                except Exception as e:  # lỗi thì không nhớ, lần sau thử lại
                    return {"ra": None, "ms": round((time.perf_counter() - t) * 1000), "hong": [f"lỗi {type(e).__name__}: {e}"]}
        return {**kho[k], "hong": cham(kho[k]["ra"], c.kiem)}

    kq = await asyncio.gather(*(mot(c, l) for c in ds for l in range(lan)))
    return {"ten": ten, "bo": phien_ban(ds), "lan": lan,
            "ca": {c.ma: {"nhom": c.nhom, "cam": c.cam, "chay": kq[i * lan:(i + 1) * lan]} for i, c in enumerate(ds)}}


def dat(ca: dict) -> float:
    return sum(not x["hong"] for x in ca["chay"]) / len(ca["chay"])
