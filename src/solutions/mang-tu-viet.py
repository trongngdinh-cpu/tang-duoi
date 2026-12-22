import numpy as np

class Mang:
    def __init__(self, vao, an, ra, hat=0):
        self.r = np.random.default_rng(hat)
        self.p = {"W1": self.r.normal(0, (2 / vao) ** 0.5, (vao, an)), "b1": np.zeros(an),
                  "W2": self.r.normal(0, (2 / an) ** 0.5, (an, ra)), "b2": np.zeros(ra)}

    def _xuoi(self, X):
        p = self.p
        z = X @ p["W1"] + p["b1"]
        h = np.maximum(z, 0)
        s = h @ p["W2"] + p["b2"]
        s = s - s.max(axis=1, keepdims=True)
        return z, h, s - np.log(np.exp(s).sum(axis=1, keepdims=True))

    def loss_grad(self, X, y):
        z, h, logp = self._xuoi(X)
        n, hang = len(X), np.arange(len(X))
        d2 = np.exp(logp)
        d2[hang, y] -= 1
        d2 /= n
        d1 = (d2 @ self.p["W2"].T) * (z > 0)
        return float(-logp[hang, y].mean()), {"W1": X.T @ d1, "b1": d1.sum(axis=0), "W2": h.T @ d2, "b2": d2.sum(axis=0)}

    def doan(self, X):
        return self._xuoi(X)[2].argmax(axis=1)

    def fit(self, X, y, lr, epoch, batch=32):
        ra = []
        for _ in range(epoch):
            tt, loss = self.r.permutation(len(X)), []
            for k in range(0, len(X), batch):
                i = tt[k:k + batch]
                L, g = self.loss_grad(X[i], y[i])
                loss.append(L)
                for t in self.p:
                    self.p[t] -= lr * g[t]
            ra.append(float(np.mean(loss)))
        return ra
