import inspect
import operator
from functools import reduce

class Khoi:
    def __init__(self, f):
        self.buoc = [f]

    @staticmethod
    def _tu(k):
        if isinstance(k, Khoi):
            return k
        if isinstance(k, dict):
            nhanh = {t: Khoi._tu(v) for t, v in k.items()}
            return Khoi(lambda x: {t: v.goi(x) for t, v in nhanh.items()})
        return Khoi(k)

    def __or__(self, khac):
        moi = Khoi(None)
        moi.buoc = self.buoc + Khoi._tu(khac).buoc
        return moi

    def __ror__(self, khac):
        return Khoi._tu(khac) | self

    @staticmethod
    def _chay(f, x):
        if inspect.isgeneratorfunction(f):
            manh = list(f(x))
            return reduce(operator.add, manh) if manh else None
        return f(x)

    def goi(self, x):
        for f in self.buoc:
            x = self._chay(f, x)
        return x

    def goi_nhieu(self, xs):
        return [self.goi(x) for x in xs]

    def chay_dan(self, x):
        *dau, cuoi = self.buoc
        for f in dau:
            x = self._chay(f, x)
        if inspect.isgeneratorfunction(cuoi):
            yield from cuoi(x)
        else:
            yield cuoi(x)
