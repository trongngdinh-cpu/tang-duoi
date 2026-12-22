import numpy as np

def lstm(x, h, c, W, U, b):
    i, f, g, o = np.split(x @ W + h @ U + b, 4, axis=1)
    mo = lambda z: 1 / (1 + np.exp(-z))
    c = mo(f) * c + mo(i) * np.tanh(g)
    return mo(o) * np.tanh(c), c
