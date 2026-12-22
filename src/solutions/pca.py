import numpy as np

def pca(X, k):
    X = np.asarray(X, dtype=float)
    Z = X - X.mean(axis=0)
    tri, vec = np.linalg.eigh(Z.T @ Z)
    tri, truc = tri[::-1], vec[:, ::-1].T[:k]
    dau = np.sign(truc[np.arange(k), np.abs(truc).argmax(axis=1)])
    truc = truc * dau[:, None]
    return Z @ truc.T, truc, tri[:k] / tri.sum()
