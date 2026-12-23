import numpy as np

def phan_du(X, y, w, b):
    e = y - (X @ w + b)  #: Phần mô hình chưa giải thích được.
    ec, Xc = e - e.mean(), X - X.mean(axis=0)
    mau = np.linalg.norm(Xc, axis=0) * np.linalg.norm(ec)
    c = np.where(mau < 1e-12, 0, Xc.T @ ec / np.where(mau < 1e-12, 1, mau))
    return e, float(e.mean()), float(np.abs(c).max())  #: Phần dư còn dính với một cột nghĩa là cột đó còn thông tin chưa được dùng hết.
