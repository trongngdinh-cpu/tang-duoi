import numpy as np

def nen(A, giu):
    U, s, Vt = np.linalg.svd(np.asarray(A, dtype=float), full_matrices=False)
    tong = (s ** 2).sum()
    k = 1 if tong == 0 else min(len(s), int(np.searchsorted(np.cumsum(s ** 2) / tong, giu - 1e-12)) + 1)
    return U[:, :k] * s[:k], Vt[:k]
