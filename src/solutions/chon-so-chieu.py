import numpy as np

class GiamChieu:
    def __init__(self, giu=0.95):
        self.giu = giu

    def fit(self, X):
        self.tb = X.mean(axis=0)
        _, s, Vt = np.linalg.svd(X - self.tb, full_matrices=False)
        tich = np.cumsum(s ** 2) / (s ** 2).sum()
        self.k = min(len(s), int(np.searchsorted(tich, self.giu - 1e-12)) + 1)
        self.truc = Vt[:self.k]
        return self

    def transform(self, X):
        return (X - self.tb) @ self.truc.T

    def inverse(self, Z):
        return Z @ self.truc + self.tb
