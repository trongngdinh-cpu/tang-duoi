import numpy as np

def phan_phoi(z, nhiet=1.0, k=None, p=1.0):
    ra, tt = np.zeros(len(z)), np.argsort(-z, kind="stable")
    if nhiet == 0:
        ra[tt[0]] = 1
        return ra
    s = z[tt] / nhiet
    q = np.exp(s - s[0])
    if k:
        q[k:] = 0
    q /= q.sum()
    q[np.cumsum(q) - q >= p - 1e-12] = 0
    if not q.any():
        q[0] = 1
    ra[tt] = q / q.sum()
    return ra
