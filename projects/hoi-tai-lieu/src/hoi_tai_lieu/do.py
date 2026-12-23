"""Đo khâu tìm trên bộ câu hỏi, và bảng bỏ thử có khoảng tin cậy."""
import json

import numpy as np


def doc_bo(file) -> list[dict]:
    """Mỗi dòng JSON: {"cau": ..., "dung": ["file.md > đề mục", ...], "loai": ...}. `dung` rỗng nghĩa là câu không có đáp án."""
    ra = []
    for i, d in enumerate(open(file, encoding="utf-8"), 1):
        if d.strip():
            x = json.loads(d)
            if not {"cau", "dung"} <= x.keys():
                raise ValueError(f"dòng {i} thiếu cau hoặc dung")
            ra.append({"loai": "chung", **x})
    return ra


def _hang(tim, c: dict, cach: str, k: int) -> int | None:
    """Đoạn đúng đầu tiên đứng thứ mấy."""
    for h, (d, _) in enumerate(tim.tim(c["cau"], k, cach), 1):
        if any(f"{d.file} > {d.muc}".startswith(x) for x in c["dung"]):
            return h
    return None


def do(tim, bo: list[dict], cach: str = "ca hai", k: int = 5) -> dict:
    co = [c for c in bo if c["dung"]]
    h = [_hang(tim, c, cach, k) for c in co]
    loai = sorted({c["loai"] for c in co})
    return {"recall": float(np.mean([x is not None for x in h])), "mrr": float(np.mean([1 / x if x else 0 for x in h])),
            "theo_loai": {l: float(np.mean([x is not None for x, c in zip(h, co) if c["loai"] == l])) for l in loai},
            "truot": [c["cau"] for x, c in zip(h, co) if x is None], "rr": [1 / x if x else 0.0 for x in h]}


def hon(a: dict, b: dict, lan: int = 4000, hat: int = 0) -> tuple[float, float, float]:
    """MRR của a hơn b bao nhiêu, kèm khoảng 95% (paired bootstrap)."""
    d = np.array(a["rr"]) - np.array(b["rr"])
    m = d[np.random.default_rng(hat).integers(0, len(d), (lan, len(d)))].mean(1)
    return float(d.mean()), *map(float, np.percentile(m, [2.5, 97.5]))
