"""Model giả nói cùng giao thức với Ollama, để chạy thử cả hệ thống mà không cần GPU. Có nút để nó hỏng hoặc chậm theo ý mình."""
import asyncio
import hashlib
import math
import os
import random
import re
import time

from fastapi import FastAPI, HTTPException, Request

app, CHIEU = FastAPI(), int(os.environ.get("CHIEU", "256"))
TT = {"hong_toi": 0.0, "cham": 0.0, "goi": 0}
NGHIA = {"tiền": "phí", "đóng": "nộp", "sách": "thư_viện", "mượn": "thư_viện", "thư": "thư_viện", "viện": "thư_viện"}


def vec(s: str) -> list[float]:
    v = [0.0] * CHIEU
    for w in re.findall(r"\w+", s.lower()):
        r = random.Random(hashlib.md5(NGHIA.get(w, w).encode()).hexdigest())
        v = [a + r.gauss(0, 1) for a in v]
    n = math.sqrt(sum(a * a for a in v)) or 1
    return [a / n for a in v]


async def truoc():
    TT["goi"] += 1
    if time.time() < TT["hong_toi"]:
        raise HTTPException(529, "quá tải")
    await asyncio.sleep(TT["cham"])


@app.get("/song")
async def song(): return {"ok": True}


@app.post("/dieu-khien")
async def dieu_khien(hong_giay: float = 0, cham: float = 0):
    TT.update(hong_toi=time.time() + hong_giay, cham=cham); return TT


@app.post("/api/embed")
async def embed(req: Request):
    await truoc(); return {"embeddings": [vec(s) for s in (await req.json())["input"]]}


@app.post("/v1/messages")
async def tin(req: Request):
    """Chép lại câu có nhiều từ chung nhất với câu hỏi, kèm số đoạn."""
    await truoc(); p = (await req.json())["messages"][0]["content"]; hoi = p.rsplit("Câu hỏi: ", 1)[1]
    bo = lambda s: {NGHIA.get(w, w) for w in re.findall(r"\w+", s.lower())}
    ung = [(len(bo(c) & bo(hoi)), -int(so), c.strip()) for so, d in re.findall(r'<doan so="(\d+)">(.*?)</doan>', p, re.S) for c in re.split(r"(?<=[.!?])\s+", d)]
    n, so, c = max(ung, default=(0, 0, "")); chu = f"{c} [{-so}]" if n >= 2 else "Tài liệu không nói."
    return {"content": [{"type": "text", "text": chu}], "stop_reason": "end_turn", "usage": {"input_tokens": len(p) // 3, "output_tokens": len(chu) // 3}}
