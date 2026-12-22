import numpy as np

def cross_entropy(z, y):
    n = len(z)
    z = z - z.max(axis=1, keepdims=True)
    logp = z - np.log(np.exp(z).sum(axis=1, keepdims=True))
    hang = np.arange(n)
    g = np.exp(logp)
    g[hang, y] -= 1
    return float(-logp[hang, y].mean()), g / n
