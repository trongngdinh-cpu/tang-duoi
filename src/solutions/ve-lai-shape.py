import numpy as np

def thu_ve(g, shape):
    g = g.sum(axis=tuple(range(g.ndim - len(shape))))
    for i, s in enumerate(shape):
        if s == 1 and g.shape[i] != 1:
            g = g.sum(axis=i, keepdims=True)
    return g
