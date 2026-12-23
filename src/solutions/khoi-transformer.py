import numpy as np

def norm(x, g, b):
    return (x - x.mean(axis=-1, keepdims=True)) / np.sqrt(x.var(axis=-1, keepdims=True) + 1e-5) * g + b  #: LayerNorm: chuẩn hóa từng hàng, rồi nhân và cộng tham số học được.

def attn(x, Wqkv, Wo, h):
    T, d = x.shape
    Q, K, V = (M.reshape(T, h, d // h).transpose(1, 0, 2) for M in np.split(x @ Wqkv, 3, axis=-1))  #: Chia đầu như bài trước.
    s = np.where(np.triu(np.ones((T, T), bool), 1), -np.inf, Q @ K.swapaxes(1, 2) / (d // h) ** 0.5)  #: Điểm số, có che tương lai.
    e = np.exp(s - s.max(axis=-1, keepdims=True))
    return (e / e.sum(axis=-1, keepdims=True) @ V).transpose(1, 0, 2).reshape(T, d) @ Wo  #: Trộn value, ghép các đầu, nhân `Wo`.

def khoi(x, p, h):
    x = x + attn(norm(x, p["g1"], p["b1"]), p["Wqkv"], p["Wo"], h)  #: Ghi thêm vào sổ phần trao đổi với các token khác.
    return x + np.maximum(norm(x, p["g2"], p["b2"]) @ p["W1"] + p["c1"], 0) @ p["W2"] + p["c2"]  #: Rồi ghi thêm phần tự suy nghĩ. Chuẩn hóa nằm **trong** nhánh, còn `x` đi thẳng.
