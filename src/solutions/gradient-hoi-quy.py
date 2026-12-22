import numpy as np

def loss_va_grad(X, y, w, lam):
    e = X @ w - y
    return float((e ** 2).mean() + lam * (w ** 2).sum()), 2 / len(X) * X.T @ e + 2 * lam * w
