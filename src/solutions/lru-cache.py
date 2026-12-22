class Nut:
    def __init__(self, k=None, v=None):
        self.k, self.v, self.truoc, self.sau = k, v, None, None

class LRU:
    def __init__(self, n):
        self.n, self.d = n, {}
        self.dau, self.cuoi = Nut(), Nut()
        self.dau.sau, self.cuoi.truoc = self.cuoi, self.dau

    def _go(self, x):
        x.truoc.sau, x.sau.truoc = x.sau, x.truoc

    def _gan_cuoi(self, x):
        x.truoc, x.sau = self.cuoi.truoc, self.cuoi
        x.truoc.sau = x.sau.truoc = x

    def lay(self, k):
        if k not in self.d:
            return -1
        x = self.d[k]
        self._go(x)
        self._gan_cuoi(x)
        return x.v

    def dat(self, k, v):
        if k in self.d:
            self._go(self.d[k])
        x = self.d[k] = Nut(k, v)
        self._gan_cuoi(x)
        if len(self.d) > self.n:
            cu = self.dau.sau
            self._go(cu)
            del self.d[cu.k]
