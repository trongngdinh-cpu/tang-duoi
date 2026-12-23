import numpy as np


class SGD:
    def __init__(self, ts, lr=0.1, momentum=0.0): self.ts, self.lr, self.mu, self.v = ts, lr, momentum, [np.zeros_like(t.x) for t in ts]

    def ve_khong(self):
        for t in self.ts:
            t.g = np.zeros_like(t.x)

    def buoc(self):
        for t, v in zip(self.ts, self.v):
            v *= self.mu; v += t.g; t.x -= self.lr * v


class Adam(SGD):
    def __init__(self, ts, lr=1e-3, b1=0.9, b2=0.999, eps=1e-8, wd=0.0):
        super().__init__(ts, lr); self.s, self.b1, self.b2, self.eps, self.wd, self.t = [np.zeros_like(t.x) for t in ts], b1, b2, eps, wd, 0

    def buoc(self):
        self.t += 1
        for t, v, s in zip(self.ts, self.v, self.s):
            v *= self.b1; v += (1 - self.b1) * t.g; s *= self.b2; s += (1 - self.b2) * t.g ** 2
            t.x -= self.lr * (v / (1 - self.b1 ** self.t) / (np.sqrt(s / (1 - self.b2 ** self.t)) + self.eps) + self.wd * t.x)
