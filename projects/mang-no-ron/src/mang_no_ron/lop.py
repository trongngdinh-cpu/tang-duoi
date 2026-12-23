import numpy as np

from .tensor import Tensor


class Lop:
    train = True

    def tham_so(self): return []
    def che_do(self, train): self.train = train
    def __call__(self, x): raise NotImplementedError


class Linear(Lop):
    def __init__(self, vao, ra, rng):
        self.W, self.b = Tensor(rng.normal(0, np.sqrt(2 / vao), (vao, ra))), Tensor(np.zeros(ra))

    def tham_so(self): return [self.W, self.b]
    def __call__(self, x): return x @ self.W + self.b


class ReLU(Lop):
    def __call__(self, x): return x.relu()


class Dropout(Lop):
    def __init__(self, p, rng): self.p, self.rng = p, rng

    def __call__(self, x):
        return x * ((self.rng.random(x.x.shape) >= self.p) / (1 - self.p)) if self.train and self.p else x


class Day(Lop):
    def __init__(self, *lop): self.lop = lop
    def tham_so(self): return [t for l in self.lop for t in l.tham_so()]

    def che_do(self, train):
        for l in self.lop:
            l.che_do(train)

    def __call__(self, x):
        for l in self.lop:
            x = l(x)
        return x


def luu(m: Lop, file) -> None:
    np.savez(file, *[t.x for t in m.tham_so()])


def nap(m: Lop, file) -> None:
    d = np.load(file)
    ts = m.tham_so()
    if len(d.files) != len(ts) or any(d[f"arr_{i}"].shape != t.x.shape for i, t in enumerate(ts)):
        raise ValueError("file không khớp với mạng này")
    for i, t in enumerate(ts):
        t.x[...] = d[f"arr_{i}"]
