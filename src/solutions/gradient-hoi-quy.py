import numpy as np

def loss_va_grad(X, y, w, lam):
    e = X @ w - y  #: Mỗi dòng sai bao nhiêu, có cả dấu.
    return float((e ** 2).mean() + lam * (w ** 2).sum()), 2 / len(X) * X.T @ e + 2 * lam * w  #: `X.T @ e` cộng dồn: đặc trưng nào hay đi cùng với sai số thì trọng số của nó phải sửa nhiều. Phần phạt kéo mọi trọng số về 0.
