import numpy as np

def gom(X, k, lan=10, hat=0):
    r, n, tot = np.random.default_rng(hat), len(X), (None, None, np.inf)
    for _ in range(lan):
        tam = [X[r.integers(n)]]
        while len(tam) < k:
            d2 = ((X[:, None] - np.array(tam)) ** 2).sum(-1).min(axis=1)
            tam.append(X[r.choice(n, p=d2 / d2.sum()) if d2.sum() > 0 else r.integers(n)])
        tam, nhan = np.array(tam, dtype=float), None
        while True:
            D = ((X[:, None] - tam) ** 2).sum(-1)
            moi = D.argmin(axis=1)
            if nhan is not None and np.array_equal(moi, nhan):
                break
            nhan, gan = moi, D.min(axis=1)
            for c in range(k):
                if (nhan == c).any():
                    tam[c] = X[nhan == c].mean(axis=0)
                else:
                    tam[c] = X[gan.argmax()]
        J = float(((X - tam[nhan]) ** 2).sum())
        if J < tot[2]:
            tot = (nhan, tam, J)
    return tot
