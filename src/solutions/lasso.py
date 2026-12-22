import numpy as np

def lasso(X, y, lam, lr=0.1, buoc=2000):
    w = np.zeros(X.shape[1])
    for _ in range(buoc):
        w = w - lr * X.T @ (X @ w - y) / len(X)
        w = np.sign(w) * np.maximum(np.abs(w) - lr * lam, 0)
    return w
