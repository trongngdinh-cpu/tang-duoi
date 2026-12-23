import numpy as np

def mixup(X, y, so_lop, alpha, r):
    n = len(X)
    lam = r.beta(alpha, alpha, n)
    lam = np.maximum(lam, 1 - lam)  #: Giữ mẫu gốc luôn chiếm phần hơn.
    ban, Y = r.permutation(n), np.eye(so_lop)[y]
    k = lam.reshape(-1, *[1] * (X.ndim - 1))
    return k * X + (1 - k) * X[ban], lam[:, None] * Y + (1 - lam[:, None]) * Y[ban]  #: Trộn ảnh thế nào thì trộn nhãn đúng thế ấy: 70% mèo, 30% chó.
