from collections import Counter, defaultdict
from math import log

class NGram:
    def __init__(self, n, V, k=0.1):
        self.n, self.V, self.k, self.dem = n, V, k, defaultdict(Counter)

    def _canh(self, truoc):
        return tuple(truoc[len(truoc) - self.n + 1:]) if self.n > 1 else ()

    def hoc(self, ids):
        for i in range(self.n - 1, len(ids)):
            self.dem[self._canh(ids[:i])][ids[i]] += 1

    def xac_suat(self, truoc):
        c = self.dem.get(self._canh(truoc), Counter())
        tong = sum(c.values()) + self.k * self.V
        return [(c[t] + self.k) / tong for t in range(self.V)] if tong else [1 / self.V] * self.V

    def loss(self, ids):
        ds = [-log(self.xac_suat(ids[max(0, i - self.n):i])[ids[i]]) for i in range(self.n - 1, len(ids))]
        return sum(ds) / len(ds)

    def sinh(self, truoc, dai, r):
        ra = list(truoc)
        for _ in range(dai):
            ra.append(r.choices(range(self.V), self.xac_suat(ra))[0])
        return ra
