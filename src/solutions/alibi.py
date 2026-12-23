import numpy as np

def alibi(q, k, v):
    h, T, dk = q.shape
    i, m = np.arange(T), 2.0 ** (-8 * np.arange(1, h + 1) / h)
    s = q @ k.swapaxes(1, 2) / dk ** 0.5 - m[:, None, None] * (i[:, None] - i)
    s = np.where(np.triu(np.ones((T, T), bool), 1), -np.inf, s)
    e = np.exp(s - s.max(axis=-1, keepdims=True))
    a = e / e.sum(axis=-1, keepdims=True)
    return a @ v, a
