import numpy as np

def chia(phep, a, b, d):
    if phep == "+":
        return d, d
    if phep == "*":
        return d * b, d * a
    if phep == "max":
        return np.where(a >= b, d, 0), np.where(a >= b, 0, d)
    return d @ b.T, a.T @ d
