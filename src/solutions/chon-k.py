import numpy as np

def chon_k(X, y, cac_k):
    D = ((X[:, None] - X[None]) ** 2).sum(axis=-1)
    np.fill_diagonal(D, np.inf)
    tt, tot = np.argsort(D, axis=1, kind="stable")[:, :-1], (None, -1.0)
    for k in sorted(cac_k):
        d = float(np.mean([np.bincount(y[h[:k]]).argmax() == t for h, t in zip(tt, y)]))
        if d >= tot[1]:
            tot = (k, d)
    return tot
