import numpy as np

class ChuY:
    def __init__(self, Wq, Wk, Wv):
        self.W = Wq, Wk, Wv
        self.xoa()

    def xoa(self):
        self.K, self.V = (np.zeros((0, w.shape[1])) for w in self.W[1:])

    @property
    def dai(self):
        return len(self.K)

    def lui(self, n):
        con = self.dai - n
        self.K, self.V = self.K[:con], self.V[:con]

    def xuoi(self, x):
        cu, (q, k, v) = self.dai, (x @ w for w in self.W)
        self.K, self.V = np.concatenate([self.K, k]), np.concatenate([self.V, v])
        s = q @ self.K.T / k.shape[1] ** 0.5
        s = np.where(np.triu(np.ones(s.shape, bool), cu + 1), -np.inf, s)
        e = np.exp(s - s.max(axis=1, keepdims=True))
        return e / e.sum(axis=1, keepdims=True) @ self.V
