import numpy as np

class BatLa:
    def __init__(self, k, phan_vi=99):
        self.k, self.phan_vi = k, phan_vi

    def _sai(self, X):
        Z = X - self.tb
        return ((Z - Z @ self.truc.T @ self.truc) ** 2).mean(axis=1)

    def fit(self, X):
        self.tb = X.mean(axis=0)
        self.truc = np.linalg.svd(X - self.tb, full_matrices=False)[2][:self.k]
        self.nguong = np.percentile(self._sai(X), self.phan_vi)
        return self

    def la(self, X):
        return self._sai(X) > self.nguong
