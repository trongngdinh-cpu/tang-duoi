from bisect import bisect_left

class Histogram:
    def __init__(self, vach):
        if any(a >= b for a, b in zip(vach, vach[1:])) or not vach:
            raise ValueError("vạch phải tăng dần")
        self.vach, self.dem, self.tong = list(vach), [0] * (len(vach) + 1), 0

    def ghi(self, x, n=1):
        self.dem[bisect_left(self.vach, x)] += n
        self.tong += x * n

    def pv(self, q):
        can, truoc = q * sum(self.dem), 0
        for i, n in enumerate(self.dem):
            if n and truoc + n >= can:
                if i == len(self.vach):
                    return self.vach[-1]
                tren = self.vach[i]
                duoi = self.vach[i - 1] if i else min(0, tren)
                return round(duoi + (tren - duoi) * (can - truoc) / n, 6)
            truoc += n
        return None if not truoc else self.vach[-1]

    def _moi(self, dem, tong):
        h = Histogram(self.vach)
        h.dem, h.tong = dem, tong
        return h

    def __add__(self, khac):
        if self.vach != khac.vach:
            raise ValueError("hai histogram khác vạch")
        return self._moi([a + b for a, b in zip(self.dem, khac.dem)], self.tong + khac.tong)

    def duoi(self, x):
        if x not in self.vach:
            raise ValueError("chỉ biết chính xác ở các vạch")
        n = sum(self.dem)
        return sum(self.dem[:self.vach.index(x) + 1]) / n if n else 1.0

    def tru(self, cu):
        if any(a < b for a, b in zip(self.dem, cu.dem)):
            return self._moi(list(self.dem), self.tong)
        return self._moi([a - b for a, b in zip(self.dem, cu.dem)], self.tong - cu.tong)
