import numpy as np

def hang(dW, giu=0.95):
    U, S, Vt = np.linalg.svd(dW, full_matrices=False)
    E = S ** 2
    r = 0 if E.sum() == 0 else min(len(S), int(np.searchsorted(np.cumsum(E) / E.sum(), giu)) + 1)
    return r, Vt[:r], U[:, :r] * S[:r]
