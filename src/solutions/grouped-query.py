import numpy as np

def gqa(X, Wq, Wk, Wv, Wo, h, hk):
    T, d = X.shape
    dk = d // h
    Q = (X @ Wq).reshape(T, h, dk).transpose(1, 0, 2)
    K, V = (np.repeat((X @ W).reshape(T, hk, dk).transpose(1, 0, 2), h // hk, axis=0) for W in (Wk, Wv))  #: Chỉ có `hk` bộ K, V, mỗi bộ dùng cho `h // hk` đầu. KV cache nhỏ đi đúng bấy nhiêu lần.
    s = np.where(np.triu(np.ones((T, T), bool), 1), -np.inf, Q @ K.swapaxes(1, 2) / dk ** 0.5)  #: Chặn không cho nhìn về sau rồi mới softmax.
    e = np.exp(s - s.max(axis=-1, keepdims=True))
    return (e / e.sum(axis=-1, keepdims=True) @ V).transpose(1, 0, 2).reshape(T, d) @ Wo
