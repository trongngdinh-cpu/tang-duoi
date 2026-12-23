"""Đọc và ghi ảnh xám dạng PGM (P5), định dạng ảnh đơn giản nhất còn dùng được."""
import re

import numpy as np


def doc_pgm(b: bytes) -> np.ndarray:
    m = re.match(rb"P5\s(?:\s*#[^\n]*\n)*\s*(\d+)\s(?:\s*#[^\n]*\n)*\s*(\d+)\s(?:\s*#[^\n]*\n)*\s*(\d+)\s", b)
    if not m:
        raise ValueError("không phải PGM nhị phân (P5)")
    rong, cao, lon = map(int, m.groups())
    if lon > 255 or len(b) - m.end() < rong * cao:
        raise ValueError("chỉ đọc ảnh 8 bit, và phải đủ dữ liệu")
    return np.frombuffer(b, np.uint8, rong * cao, m.end()).reshape(cao, rong).copy()


def ghi_pgm(a: np.ndarray) -> bytes:
    a = np.clip(np.rint(a), 0, 255).astype(np.uint8)
    return b"P5\n%d %d\n255\n" % (a.shape[1], a.shape[0]) + a.tobytes()
