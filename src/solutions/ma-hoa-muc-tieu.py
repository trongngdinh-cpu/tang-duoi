class MaHoa:
    def __init__(self, m=10):
        self.m = m

    def _ma(self, c):
        tong, dem = self.so.get(c, (0, 0))
        return (tong + self.m * self.chung) / (dem + self.m)

    def fit_transform(self, loai, y):
        self.so, self.chung, ra = {}, sum(y) / len(y), []
        for c, v in zip(loai, y):
            ra.append(self._ma(c))
            tong, dem = self.so.get(c, (0, 0))
            self.so[c] = (tong + v, dem + 1)
        return ra

    def transform(self, loai):
        return [self._ma(c) for c in loai]
