import numpy as np

def phan_du(X, y, w, b):
    e = y - (X @ w + b)
    ec, Xc = e - e.mean(), X - X.mean(axis=0)
    mau = np.linalg.norm(Xc, axis=0) * np.linalg.norm(ec)
    c = np.where(mau < 1e-12, 0, Xc.T @ ec / np.where(mau < 1e-12, 1, mau))
    return e, float(e.mean()), float(np.abs(c).max())
