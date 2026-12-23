import numpy as np

class IVF:
    def __init__(self, X, k, vong=10, hat=0):
        self.X = X
        C = X[np.random.default_rng(hat).choice(len(X), k, replace=False)].copy()
        for _ in range(vong):
            g = (X @ C.T).argmax(axis=1)
            for j in range(k):
                if (g == j).any():
                    m = X[g == j].mean(axis=0)
                    C[j] = m / max(np.linalg.norm(m), 1e-12)
        g = (X @ C.T).argmax(axis=1)
        self.C, self.vung = C, [np.nonzero(g == j)[0] for j in range(k)]

    def tim(self, q, top, p):
        ids = np.sort(np.concatenate([self.vung[j] for j in np.argsort(-(self.C @ q))[:p]]))
        return ids[np.argsort(-(self.X[ids] @ q), kind="stable")[:top]], len(ids)
