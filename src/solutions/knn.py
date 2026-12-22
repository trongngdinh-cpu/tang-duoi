import numpy as np

class KNN:
    def __init__(self, k=3):
        self.k = k

    def fit(self, X, y):
        self.X, self.y = np.asarray(X, dtype=float), list(y)
        return self

    def _mot(self, q):
        d = np.linalg.norm(self.X - q, axis=1)
        phieu = {}
        for i in np.argsort(d, kind="stable")[:self.k]:
            so, tong = phieu.get(self.y[i], (0, 0.0))
            phieu[self.y[i]] = (so - 1, tong + d[i])
        return min(phieu, key=phieu.get)

    def predict(self, Q):
        return [self._mot(q) for q in np.asarray(Q, dtype=float)]
