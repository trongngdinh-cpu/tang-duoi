"""Vòng lặp của agent. Không framework: model nói muốn gọi gì, ta gọi, rồi đưa kết quả lại."""
import asyncio
import json
from collections import Counter
from dataclasses import dataclass, field


@dataclass
class KetQua:
    chu: str
    ly_do: str                      # xong | het buoc | het token | mac ket
    buoc: int
    token: int
    goi: list = field(default_factory=list)   # (tên, đối số, có lỗi không)


async def chay(cau: str, model, cong_cu: list, he_thong: str = "", toi_da_buoc: int = 12, toi_da_token: int = 60_000, ghi=None, tin: list | None = None) -> KetQua:
    """`model(he_thong, tin, mo_ta_cong_cu, ep_tra_loi)` trả về {"content": [khối...], "stop_reason", "usage"}.

    `ghi(dict)` được gọi sau mỗi bước để lưu vết. Đưa lại `tin` đã lưu thì chạy tiếp từ đó.
    """
    kho = {c.ten: c for c in cong_cu}
    mo_ta = [c.mo_ta for c in cong_cu]
    tin = tin if tin is not None else [{"role": "user", "content": cau}]
    goi, token, lap = [], 0, Counter()
    for buoc in range(1, toi_da_buoc + 1):
        ly_do = "het token" if token >= toi_da_token else "het buoc" if buoc == toi_da_buoc else "mac ket" if lap and max(lap.values()) >= 3 else None
        r = await model(he_thong, tin, mo_ta, ly_do is not None)
        token += r["usage"]["input_tokens"] + r["usage"]["output_tokens"]
        tin.append({"role": "assistant", "content": r["content"]})
        viec = [k for k in r["content"] if k["type"] == "tool_use"]
        chu = "".join(k["text"] for k in r["content"] if k["type"] == "text")
        if ghi:
            ghi({"buoc": buoc, "tin": tin[-1], "token": token})
        if not viec or ly_do:
            if viec:
                tin.pop()  # đã ép trả lời mà vẫn đòi gọi hàm: đừng để lại lời gọi không có kết quả
            return KetQua(chu, ly_do or "xong", buoc, token, goi)

        async def mot(k):
            c = kho.get(k["name"])
            s, loi = await c.chay(k["input"]) if c else (f"không có công cụ {k['name']!r}, chỉ có {list(kho)}", True)
            return {"type": "tool_result", "tool_use_id": k["id"], "content": s, "is_error": loi}

        ket = await asyncio.gather(*map(mot, viec))
        for k, x in zip(viec, ket):
            goi.append((k["name"], k["input"], x["is_error"]))
            lap[json.dumps([k["name"], k["input"], x["content"]], sort_keys=True, ensure_ascii=False)] += 1
        tin.append({"role": "user", "content": list(ket)})
        if ghi:
            ghi({"buoc": buoc, "tin": tin[-1], "token": token})
    raise AssertionError("không tới đây được")
