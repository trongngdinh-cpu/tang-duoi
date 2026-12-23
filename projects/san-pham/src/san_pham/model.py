"""Hai lời gọi ra ngoài: nhúng và trả lời. Nói chuyện được với Ollama hoặc với model giả."""
import httpx

from .cau_hinh import KHOA_MODEL, MODEL, MODEL_URL, NHUNG


def client() -> httpx.AsyncClient:
    return httpx.AsyncClient(base_url=MODEL_URL, timeout=httpx.Timeout(5, read=60), headers={"x-api-key": KHOA_MODEL, "anthropic-version": "2023-06-01"})


async def nhung(c: httpx.AsyncClient, ds: list[str]) -> list[str]:
    r = await c.post("/api/embed", json={"model": NHUNG, "input": ds})
    r.raise_for_status()
    return ["[" + ",".join(f"{x:.6g}" for x in v) + "]" for v in r.json()["embeddings"]]  # dạng chữ mà pgvector đọc được


async def tra_loi(c: httpx.AsyncClient, p: str) -> str:
    r = await c.post("/v1/messages", json={"model": MODEL, "max_tokens": 500, "messages": [{"role": "user", "content": p}]})
    r.raise_for_status()
    return "".join(k["text"] for k in r.json()["content"] if k["type"] == "text")
