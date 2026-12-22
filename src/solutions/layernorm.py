import numpy as np

def chuan(x, gamma, beta=None, eps=1e-5):
    if beta is None:
        return gamma * x / np.sqrt((x ** 2).mean(axis=-1, keepdims=True) + eps)
    tb, ps = x.mean(axis=-1, keepdims=True), x.var(axis=-1, keepdims=True)
    return gamma * (x - tb) / np.sqrt(ps + eps) + beta
