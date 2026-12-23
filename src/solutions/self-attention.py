import numpy as np

def attention(X, Wq, Wk, Wv, nhan_qua=True):
    Q, K, V = X @ Wq, X @ Wk, X @ Wv
    s = Q @ K.swapaxes(-1, -2) / K.shape[-1] ** 0.5
    if nhan_qua:
        s = np.where(np.triu(np.ones(s.shape[-2:], bool), 1), -np.inf, s)
    e = np.exp(s - s.max(axis=-1, keepdims=True))
    a = e / e.sum(axis=-1, keepdims=True)
    return a @ V, a
