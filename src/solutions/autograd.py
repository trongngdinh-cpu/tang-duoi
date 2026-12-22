import math

class So:
    def __init__(self, v, cha=()):
        self.v, self.g, self.cha = v, 0.0, cha
        self._nguoc = lambda: None

    @staticmethod
    def _doi(x):
        return x if isinstance(x, So) else So(x)

    def __add__(self, khac):
        khac = So._doi(khac)
        ra = So(self.v + khac.v, (self, khac))

        def nguoc():
            self.g += ra.g
            khac.g += ra.g
        ra._nguoc = nguoc
        return ra

    def __mul__(self, khac):
        khac = So._doi(khac)
        ra = So(self.v * khac.v, (self, khac))

        def nguoc():
            self.g += khac.v * ra.g
            khac.g += self.v * ra.g
        ra._nguoc = nguoc
        return ra

    def __pow__(self, k):
        ra = So(self.v ** k, (self,))

        def nguoc():
            self.g += k * self.v ** (k - 1) * ra.g
        ra._nguoc = nguoc
        return ra

    def exp(self):
        ra = So(math.exp(self.v), (self,))

        def nguoc():
            self.g += ra.v * ra.g
        ra._nguoc = nguoc
        return ra

    def relu(self):
        ra = So(max(0.0, self.v), (self,))

        def nguoc():
            self.g += ra.g if self.v > 0 else 0.0
        ra._nguoc = nguoc
        return ra

    def __neg__(self):
        return self * -1

    def __sub__(self, khac):
        return self + So._doi(khac) * -1

    def __rsub__(self, khac):
        return So._doi(khac) - self

    def __truediv__(self, khac):
        return self * So._doi(khac) ** -1

    def __rtruediv__(self, khac):
        return So._doi(khac) / self

    __radd__, __rmul__ = __add__, __mul__

    def backward(self):
        thu_tu, xem, chong = [], set(), [(self, False)]
        while chong:
            n, mo = chong.pop()
            if mo:
                thu_tu.append(n)
            elif id(n) not in xem:
                xem.add(id(n))
                chong.append((n, True))
                chong += [(c, False) for c in n.cha]
        for n in thu_tu:
            if n.cha:
                n.g = 0.0
        self.g = 1.0
        for n in reversed(thu_tu):
            n._nguoc()
