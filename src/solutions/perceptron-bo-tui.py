import numpy as np

def pocket(X, y, luot=50):
    w, b = np.zeros(X.shape[1]), 0.0
    loi = lambda: int(((X @ w + b >= 0) != y).sum())
    tot = (w, b, loi())
    for _ in range(luot):
        for x, t in zip(X, y):
            sai = int(t) - int(w @ x + b >= 0)
            if sai:
                w, b = w + sai * x, b + sai
                e = loi()
                if e < tot[2]:
                    tot = (w, b, e)
                if e == 0:
                    return tot
    return tot
