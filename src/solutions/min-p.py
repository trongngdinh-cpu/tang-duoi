import numpy as np

def min_p(z, nguong, nhiet=1.0):
    s = z - z.max()
    s = np.where(np.exp(s) < nguong - 1e-12, -np.inf, s) / nhiet
    e = np.exp(s)
    return e / e.sum()
