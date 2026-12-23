import numpy as np

def ppmi(M, a=1.0):
    p, hang = M / M.sum(), M.sum(axis=1) / M.sum()
    cot = M.sum(axis=0) ** a
    ky_vong = hang[:, None] * (cot / cot.sum())
    ra, k = np.zeros_like(p), M > 0
    ra[k] = np.log(p[k] / ky_vong[k])
    return np.maximum(ra, 0)
