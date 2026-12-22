import numpy as np

def gan_nhat(X, q, k):
    X = np.asarray(X, dtype=float)
    d = ((X - np.asarray(q)) ** 2).sum(axis=1)
    return np.argsort(d, kind="stable")[:k].tolist()
