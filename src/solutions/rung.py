import numpy as np

class Cay:
    def __init__(self, sau, cot, r):
        self.sau, self.cot, self.r = sau, cot, r

    def fit(self, X, y):
        self.goc = self._dung(X, y, 0)
        return self

    def _dung(self, X, y, sau):
        la, tot = int(np.bincount(y).argmax()), (np.inf, None, None)
        if sau == self.sau or (y == y[0]).all():
            return la
        for j in self.r.choice(X.shape[1], self.cot, replace=False):
            tt = np.argsort(X[:, j]); v, L = X[tt, j], np.eye(y.max() + 1)[y[tt]].cumsum(axis=0)
            n = np.arange(1, len(y)); g = len(y) - (L[:-1] ** 2).sum(1) / n - ((L[-1] - L[:-1]) ** 2).sum(1) / (len(y) - n)
            g[v[1:] == v[:-1]] = np.inf
            k = int(g.argmin())
            if g[k] < tot[0]:
                tot = (g[k], j, (v[k] + v[k + 1]) / 2)
        if tot[1] is None:
            return la
        _, j, t = tot
        L = X[:, j] <= t
        return j, t, self._dung(X[L], y[L], sau + 1), self._dung(X[~L], y[~L], sau + 1)

    def predict(self, X):
        ra = np.empty(len(X), dtype=int)
        def di(n, i):
            if isinstance(n, tuple):
                L = X[i, n[0]] <= n[1]; di(n[2], i[L]); di(n[3], i[~L])
            else:
                ra[i] = n
        di(self.goc, np.arange(len(X)))
        return ra


class Rung:
    def __init__(self, so_cay=50, sau=8, cot=None, hat=0):
        self.so_cay, self.sau, self.cot, self.hat = so_cay, sau, cot, hat

    def fit(self, X, y):
        r, (n, d) = np.random.default_rng(self.hat), X.shape
        cot = self.cot or max(1, int(d ** 0.5))
        self.k, self.cay = int(y.max()) + 1, []
        phieu = np.zeros((n, self.k))
        for _ in range(self.so_cay):
            i = r.integers(0, n, n)
            c = Cay(self.sau, cot, r).fit(X[i], y[i])
            self.cay.append(c)
            ngoai = np.setdiff1d(np.arange(n), i)
            phieu[ngoai, c.predict(X[ngoai])] += 1
        co = phieu.sum(axis=1) > 0
        self.oob = float((phieu[co].argmax(axis=1) == y[co]).mean())
        return self

    def predict(self, X):
        phieu = np.zeros((len(X), self.k))
        for c in self.cay:
            phieu[np.arange(len(X)), c.predict(X)] += 1
        return phieu.argmax(axis=1)
