import numpy as np

def gradient(f, w, h=1e-5):
    w = np.array(w, dtype=float)
    g = np.zeros_like(w)
    for i in np.ndindex(w.shape):
        cu = w[i]
        w[i] = cu + h
        cao = f(w)
        w[i] = cu - h
        thap = f(w)
        w[i] = cu
        g[i] = (cao - thap) / (2 * h)
    return g
