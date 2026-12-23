import numpy as np

def rope(x, bat_dau=0, goc=10000.0):
    T, d = x.shape[-2:]
    g = (bat_dau + np.arange(T))[:, None] * goc ** (-np.arange(0, d, 2) / d)
    a, b, c, s = x[..., ::2], x[..., 1::2], np.cos(g), np.sin(g)
    y = np.empty(x.shape)
    y[..., ::2], y[..., 1::2] = a * c - b * s, a * s + b * c
    return y
