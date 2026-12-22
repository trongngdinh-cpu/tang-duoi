import numpy as np

def xuoi(x, khoi, p_cuoi, train, r):
    for i, F in enumerate(khoi):
        p = p_cuoi * (i + 1) / len(khoi)
        giu = (r.random((len(x), 1)) >= p) / (1 - p) if train else 1.0
        x = x + F(x) * giu
    return x
