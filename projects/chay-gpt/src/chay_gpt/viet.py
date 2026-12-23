"""Chọn token và viết tiếp."""
from collections.abc import Iterator

import numpy as np

from .mo_hinh import GPT, softmax


def chon(logits: np.ndarray, nhiet: float, top_k: int, top_p: float, rng: np.random.Generator) -> int:
    if nhiet == 0:
        return int(logits.argmax())
    p = softmax(np.asarray(logits, float) / nhiet)
    thu_tu = np.argsort(-p, kind="stable")
    if top_k:
        thu_tu = thu_tu[:top_k]
    giu = p[thu_tu]
    if top_p < 1:
        n = int(np.searchsorted(np.cumsum(giu), top_p) + 1)  # ít nhất một token
        thu_tu, giu = thu_tu[:n], giu[:n]
    return int(rng.choice(thu_tu, p=giu / giu.sum()))


def viet(m: GPT, dau: str, dai: int, nhiet=0.8, top_k=0, top_p=1.0, hat=0) -> Iterator[str]:
    """Phát từng ký tự. Đầy cửa sổ thì giữ nửa sau rồi chạy lại từ đó."""
    rng, ids = np.random.default_rng(hat), m.ma_hoa(dau)
    if not ids:
        raise ValueError("cần ít nhất một ký tự mồi")
    ids, cache = ids[-m.T:], []
    logits = m.chay(ids, cache)[-1]
    for _ in range(dai):
        i = chon(logits, nhiet, top_k, top_p, rng)
        yield m.bang[i]
        if len(ids) == m.T:
            ids, cache = ids[-(m.T // 2):] + [i], []
            logits = m.chay(ids, cache)[-1]
        else:
            ids.append(i)
            logits = m.chay([i], cache)[-1]
