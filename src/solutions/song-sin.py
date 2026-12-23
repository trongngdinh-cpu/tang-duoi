import numpy as np

def bang(T, d):
    g = np.arange(T)[:, None] * 10000.0 ** (-np.arange(0, d, 2) / d)
    P = np.empty((T, d))
    P[:, ::2], P[:, 1::2] = np.sin(g), np.cos(g)
    return P
