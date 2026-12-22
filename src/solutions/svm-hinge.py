import numpy as np

class SVM:
    def __init__(self, lam=0.01, buoc=3000):
        self.lam, self.buoc = lam, buoc

    def fit(self, X, y):
        n, w, b = len(X), np.zeros(X.shape[1]), 0.0
        tw, tb, dem, t0 = np.zeros_like(w), 0.0, 0, 1 / self.lam
        for t in range(self.buoc):
            lr = 1 / (self.lam * (t + t0))
            v = y * (X @ w + b) < 1
            w = w - lr * (self.lam * w - (y[v, None] * X[v]).sum(axis=0) / n)
            b = b + lr * y[v].sum() / n
            if t >= self.buoc // 2:
                tw, tb, dem = tw + w, tb + b, dem + 1
        self.w, self.b = tw / dem, tb / dem
        return self

    def diem(self, X):
        return X @ self.w + self.b

    def predict(self, X):
        return np.where(self.diem(X) >= 0, 1, -1)
