"""Tensor biết tính đạo hàm. Mỗi phép toán nhớ cha của nó và cách chia gradient về cho cha."""
import numpy as np


def _co_lai(g, co):
    """Broadcast đã nhân bản dữ liệu thì gradient phải cộng dồn về đúng cỡ ban đầu."""
    while g.ndim > len(co):
        g = g.sum(0)
    for i, n in enumerate(co):
        if n == 1 and g.shape[i] != 1:
            g = g.sum(i, keepdims=True)
    return g


class Tensor:
    __array_priority__ = 100

    def __init__(self, x, cha=()):
        self.x = np.asarray(x, float)
        self.g = np.zeros_like(self.x)
        self.cha, self.lui = cha, lambda: None

    def _moi(self, x, cha, lui):
        ra = Tensor(x, cha)
        ra.lui = lambda: lui(ra.g)
        return ra

    def __add__(self, o):
        o = o if isinstance(o, Tensor) else Tensor(o)
        def lui(g):
            self.g += _co_lai(g, self.x.shape); o.g += _co_lai(g, o.x.shape)
        return self._moi(self.x + o.x, (self, o), lui)

    def __mul__(self, o):
        o = o if isinstance(o, Tensor) else Tensor(o)
        def lui(g):
            self.g += _co_lai(g * o.x, self.x.shape); o.g += _co_lai(g * self.x, o.x.shape)
        return self._moi(self.x * o.x, (self, o), lui)

    def __pow__(self, n):
        def lui(g): self.g += g * n * self.x ** (n - 1)
        return self._moi(self.x ** n, (self,), lui)

    def __matmul__(self, o):
        def lui(g):
            self.g += g @ o.x.T; o.g += self.x.T @ g
        return self._moi(self.x @ o.x, (self, o), lui)

    __radd__, __rmul__ = __add__, __mul__
    def __neg__(self): return self * -1
    def __sub__(self, o): return self + (-o if isinstance(o, Tensor) else -np.asarray(o, float))
    def __rsub__(self, o): return -self + o
    def __truediv__(self, o): return self * (o ** -1 if isinstance(o, Tensor) else 1 / np.asarray(o, float))

    def relu(self):
        def lui(g): self.g += g * (self.x > 0)
        return self._moi(np.maximum(0, self.x), (self,), lui)

    def tanh(self):
        t = np.tanh(self.x)
        def lui(g): self.g += g * (1 - t * t)
        return self._moi(t, (self,), lui)

    def sum(self, axis=None):
        def lui(g): self.g += np.broadcast_to(g if axis is None else np.expand_dims(g, axis), self.x.shape)
        return self._moi(self.x.sum(axis), (self,), lui)

    def mean(self): return self.sum() * (1 / self.x.size)

    def cross_entropy(self, y):
        """Softmax và log gộp làm một: vừa ổn định, vừa có gradient gọn là p - y."""
        z = self.x - self.x.max(1, keepdims=True); p = np.exp(z); p /= p.sum(1, keepdims=True); n = np.arange(len(y))
        def lui(g):
            d = p.copy(); d[n, y] -= 1; self.g += g * d / len(y)
        return self._moi(-(z[n, y] - np.log(np.exp(z).sum(1))).mean(), (self,), lui)

    def backward(self):
        thu_tu, da, xet = [], set(), [(self, False)]
        while xet:  # không đệ quy, để mạng sâu không tràn stack
            t, xong = xet.pop()
            if xong:
                thu_tu.append(t)
            elif id(t) not in da:
                da.add(id(t)); xet.append((t, True)); xet += [(c, False) for c in t.cha]
        self.g = np.ones_like(self.x)
        for t in reversed(thu_tu):
            t.lui()
