import numpy as np

def kich_hoat(ten, z):
    s = 1 / (1 + np.exp(-z))
    if ten == "sigmoid":
        return s, s * (1 - s)
    if ten == "tanh":
        t = np.tanh(z)
        return t, 1 - t * t
    if ten == "relu":
        return np.maximum(z, 0), (z > 0).astype(float)
    if ten == "leaky":
        return np.where(z > 0, z, 0.01 * z), np.where(z > 0, 1.0, 0.01)
    return z * s, s + z * s * (1 - s)
