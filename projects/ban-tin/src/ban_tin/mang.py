"""Lấy bài từ Hacker News. Hàm gọi mạng thật được đưa vào từ ngoài để test được."""
import asyncio
from collections.abc import Awaitable, Callable

import httpx

from .loi import Bai, tu_json

GOC = "https://hacker-news.firebaseio.com/v0/"
Lay = Callable[[str], Awaitable]


class LoiTam(Exception):
    """Lỗi có thể hết nếu chờ rồi gọi lại"""


def tao_lay(client: httpx.AsyncClient) -> Lay:
    async def lay(duong: str):
        try:
            r = await client.get(GOC + duong)
        except httpx.TransportError as e:
            raise LoiTam(str(e)) from e
        if r.status_code == 429 or r.status_code >= 500:
            raise LoiTam(f"máy chủ trả về {r.status_code}")
        r.raise_for_status()
        return r.json()
    return lay


async def thu_lai(viec, lan: int = 3, ngu=asyncio.sleep):
    for i in range(lan):
        try:
            return await viec()
        except LoiTam:
            if i == lan - 1:
                raise
            await ngu(2 ** i)


async def lay_top(lay: Lay, n: int, cung_luc: int = 10, ngu=asyncio.sleep) -> list[Bai]:
    ids = (await thu_lai(lambda: lay("topstories.json"), ngu=ngu))[:n]
    cua = asyncio.Semaphore(cung_luc)

    async def mot(i: int) -> Bai | None:
        async with cua:
            try:
                return tu_json(await thu_lai(lambda: lay(f"item/{i}.json"), ngu=ngu))
            except LoiTam:
                return None

    return [b for b in await asyncio.gather(*(mot(i) for i in ids)) if b]
