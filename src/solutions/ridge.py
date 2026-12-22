import numpy as np

def ridge(X, y, lam):
    mx, my = X.mean(axis=0), y.mean()
    Z = X - mx
    w = np.linalg.solve(Z.T @ Z + lam * np.eye(X.shape[1]), Z.T @ (y - my))
    return w, float(my - mx @ w)
