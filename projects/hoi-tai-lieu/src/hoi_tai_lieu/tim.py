"""Tìm theo chữ, theo nghĩa, rồi ghép bằng thứ hạng."""
import math
import re
from collections import Counter

import numpy as np

from .cat import Doan


def tu(s: str) -> list[str]:
    w = re.findall(r"\w+", s.lower())
    return w + [f"{a}_{b}" for a, b in zip(w, w[1:])]


class Tim:
    def __init__(self, doan: list[Doan], v: np.ndarray, nhung):
        self.doan, self.v, self.nhung = doan, v, nhung
        dem = [Counter(tu(d.de_nhung)) for d in doan]
        self.dai = np.array([sum(c.values()) for c in dem], float)
        self.dao: dict[str, list[tuple[int, int]]] = {}
        for i, c in enumerate(dem):
            for w, n in c.items():
                self.dao.setdefault(w, []).append((i, n))

    def chu(self, cau: str) -> np.ndarray:
        s, n = np.zeros(len(self.doan)), len(self.doan)
        for w in set(tu(cau)):
            ds = self.dao.get(w, [])
            idf = math.log(1 + (n - len(ds) + 0.5) / (len(ds) + 0.5))
            for i, tf in ds:
                s[i] += idf * tf * 2.2 / (tf + 1.2 * (0.25 + 0.75 * self.dai[i] / self.dai.mean()))
        return s

    def nghia(self, cau: str) -> np.ndarray:
        q = np.asarray(self.nhung([cau])[0], np.float32)
        return self.v @ (q / max(np.linalg.norm(q), 1e-9))

    def tim(self, cau: str, k: int = 5, cach: str = "ca hai", loc=None) -> list[tuple[Doan, float]]:
        """`cach`: "chu", "nghia" hoặc "ca hai". `loc(doan)` lọc TRƯỚC khi lấy k, để không bao giờ trả về thiếu hay lộ."""
        if not self.doan:
            return []
        duoc = [i for i, d in enumerate(self.doan) if loc is None or loc(d)]
        diem = np.zeros(len(self.doan))
        for ten, f in (("chu", self.chu), ("nghia", self.nghia)):
            if cach in (ten, "ca hai"):
                s = f(cau)
                xep = sorted((i for i in duoc if ten == "nghia" or s[i] > 0), key=lambda i: (-s[i], i))
                for h, i in enumerate(xep):
                    diem[i] += 1 / (61 + h)
        return [(self.doan[i], float(diem[i])) for i in sorted(duoc, key=lambda i: (-diem[i], i))[:k] if diem[i] > 0]
