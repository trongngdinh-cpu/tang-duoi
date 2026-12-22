import numpy as np

def chieu(X, k, hat=0):
    Z = X @ (np.random.default_rng(hat).normal(size=(X.shape[1], k)) / np.sqrt(k))
    i, j = np.triu_indices(len(X), 1)
    kc = lambda A: np.linalg.norm(A[i] - A[j], axis=1)
    return Z, float(np.abs(kc(Z) / kc(X) - 1).max())
