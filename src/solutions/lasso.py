import numpy as np

def lasso(X, y, lam, lr=0.1, buoc=2000):
    w = np.zeros(X.shape[1])
    for _ in range(buoc):
        w = w - lr * X.T @ (X @ w - y) / len(X)  #: Một bước gradient bình thường cho phần loss.
        w = np.sign(w) * np.maximum(np.abs(w) - lr * lam, 0)  #: Kéo mọi trọng số về phía 0 một khoảng cố định, chạm 0 thì dừng. Nhờ vậy có trọng số bằng **đúng** 0, tức là đặc trưng bị loại.
    return w
