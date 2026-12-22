import numpy as np

class Cay:
    def __init__(self, sau=3, it_nhat=1):
        self.sau, self.it_nhat = sau, it_nhat

    def fit(self, X, y):
        self.goc = self._dung(X, y, 0)
        return self

    def _cat(self, X, y):
        tot = (np.inf, None, None)
        lan = lambda v: len(v) - (np.bincount(v) ** 2).sum() / len(v)
        for j in range(X.shape[1]):
            u = np.unique(X[:, j])
            for t in (u[1:] + u[:-1]) / 2:
                trai = X[:, j] <= t
                k = trai.sum()
                if min(k, len(y) - k) < self.it_nhat:
                    continue
                g = lan(y[trai]) + lan(y[~trai])
                if g < tot[0] - 1e-12:
                    tot = (g, j, t)
        return tot

    def _dung(self, X, y, sau):
        la = int(np.bincount(y).argmax())
        if sau == self.sau or len(np.unique(y)) == 1:
            return la
        _, j, t = self._cat(X, y)
        if j is None:
            return la
        trai = X[:, j] <= t
        return j, t, self._dung(X[trai], y[trai], sau + 1), self._dung(X[~trai], y[~trai], sau + 1)

    def predict(self, X):
        ra = []
        for x in X:
            n = self.goc
            while isinstance(n, tuple):
                n = n[2] if x[n[0]] <= n[1] else n[3]
            ra.append(n)
        return np.array(ra)
