class MotNguong:
    def fit(self, x, y):
        it_nhat = len(y) + 1
        for t in sorted(set(x)):
            for d in (1, -1):
                sai = sum(a != b for a, b in zip(self._doan(x, t, d), y))
                if sai < it_nhat:
                    it_nhat, self.t, self.d = sai, t, d
        return self

    @staticmethod
    def _doan(x, t, d):
        return [int((v >= t) == (d == 1)) for v in x]

    def predict(self, x):
        return self._doan(x, self.t, self.d)
