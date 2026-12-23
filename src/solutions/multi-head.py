import numpy as np

def multi_head(X, Wqkv, Wo, h, nhan_qua=True):
    B, T, d = X.shape
    if d % h:
        raise ValueError(f"{d} chiều không chia đều cho {h} đầu")
    Q, K, V = (M.reshape(B, T, h, d // h).transpose(0, 2, 1, 3) for M in np.split(X @ Wqkv, 3, axis=-1))
    s = Q @ K.swapaxes(-1, -2) / (d // h) ** 0.5
    if nhan_qua:
        s = np.where(np.triu(np.ones((T, T), bool), 1), -np.inf, s)
    e = np.exp(s - s.max(axis=-1, keepdims=True))
    a = e / e.sum(axis=-1, keepdims=True)
    return (a @ V).transpose(0, 2, 1, 3).reshape(B, T, d) @ Wo, a
