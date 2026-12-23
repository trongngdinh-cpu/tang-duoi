"""Gọi model bằng HTTP thuần theo giao thức Messages API, đọc luồng SSE."""
import asyncio
import json
from collections.abc import AsyncIterator
from dataclasses import dataclass

import httpx


@dataclass
class Xong:
    ly_do: str
    vao: int
    ra: int


class LoiModel(Exception):
    def __init__(self, ma: int, chu: str):
        super().__init__(f"{ma}: {chu}")
        self.ma = ma


async def su_kien(dong: AsyncIterator[str]) -> AsyncIterator[dict]:
    """Ghép các dòng `data:` thành từng sự kiện JSON. Dòng trống kết thúc một sự kiện."""
    dem: list[str] = []
    async for d in dong:
        if d.startswith("data:"):
            dem.append(d[5:].removeprefix(" "))
        elif not d and dem:
            yield json.loads("\n".join(dem))
            dem = []
    if dem:
        yield json.loads("\n".join(dem))


async def goi(client: httpx.AsyncClient, model: str, he_thong: str, tin: list[dict], toi_da: int = 800, thu: int = 3, ngu=asyncio.sleep) -> AsyncIterator[str | Xong]:
    """Phát từng mẩu chữ, cuối cùng là một Xong. Chỉ thử lại khi CHƯA phát chữ nào."""
    than = {"model": model, "max_tokens": toi_da, "system": he_thong, "messages": tin, "stream": True}
    for lan in range(thu):
        da_phat, vao, ra, ly_do = False, 0, 0, None
        try:
            async with client.stream("POST", "/v1/messages", json=than) as r:
                if r.status_code != 200:
                    raise LoiModel(r.status_code, (await r.aread()).decode("utf-8", "replace")[:200])
                async for s in su_kien(r.aiter_lines()):
                    match s["type"]:
                        case "message_start":
                            vao = s["message"]["usage"]["input_tokens"]
                        case "content_block_delta" if s["delta"].get("type") == "text_delta":
                            da_phat = True
                            yield s["delta"]["text"]
                        case "message_delta":
                            ly_do, ra = s["delta"]["stop_reason"], s["usage"]["output_tokens"]
                        case "error":
                            raise LoiModel(529 if s["error"]["type"] == "overloaded_error" else 500, s["error"]["message"])
                if ly_do is None:
                    raise LoiModel(502, "luồng đứt giữa chừng")
                yield Xong(ly_do, vao, ra)
                return
        except (LoiModel, httpx.TransportError) as e:
            tam = isinstance(e, httpx.TransportError) or e.ma in (429, 500, 502, 503, 529)
            if da_phat or not tam or lan == thu - 1:
                raise e if isinstance(e, LoiModel) else LoiModel(503, repr(e)) from e
            await ngu(2 ** lan)
