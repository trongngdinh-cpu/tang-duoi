import numpy as np

class Kho:
    def __init__(self, d):
        self.d, self.o, self.M = d, {}, None

    def __len__(self):
        return len(self.o)

    def them(self, id, v, **meta):
        v = np.asarray(v, float)
        n = np.linalg.norm(v)
        if v.shape != (self.d,) or n == 0:
            raise ValueError(f"cần vector khác 0, dài {self.d}")
        self.o.pop(id, None)
        self.o[id], self.M = (v / n, meta), None

    def xoa(self, id):
        del self.o[id]
        self.M = None

    def tim(self, q, k=5, nguong=-1.0, loc=None):
        if not self.o:
            return []
        if self.M is None:
            self.M, self.ids = np.array([v for v, _ in self.o.values()]), list(self.o)
        q = np.asarray(q, float)
        s = self.M @ (q / np.linalg.norm(q))
        if loc:
            s = np.where([loc(m) for _, m in self.o.values()], s, -np.inf)
        tt = np.argsort(-s, kind="stable")[:k]
        return [(self.ids[i], round(float(s[i]), 4), self.o[self.ids[i]][1]) for i in tt if s[i] >= nguong and np.isfinite(s[i])]
