import numpy as np

def gpt(ids, p, h):
    T, tu = len(ids), p["tu.weight"]
    if T > len(p["vt.weight"]):  #: Bảng vị trí có hạn. Câu dài hơn thì phải báo, không được âm thầm cắt.
        raise ValueError(f"câu dài {T}, model chỉ biết {len(p['vt.weight'])} vị trí")
    d = tu.shape[1]

    def norm(x, ten):
        return (x - x.mean(-1, keepdims=True)) / np.sqrt(x.var(-1, keepdims=True) + 1e-5) * p[ten + ".weight"] + p[ten + ".bias"]  #: LayerNorm, lấy trọng số theo tên trong dict.

    def linear(x, ten):
        return x @ p[ten + ".weight"].T + p.get(ten + ".bias", 0)  #: PyTorch lưu ma trận theo (ra, vào) nên phải chuyển vị.

    def chu_y(x, k):
        Q, K, V = (M.reshape(T, h, d // h).transpose(1, 0, 2) for M in np.split(linear(x, k + "qkv"), 3, axis=-1))  #: Attention nhiều đầu.
        s = np.where(np.triu(np.ones((T, T), bool), 1), -np.inf, Q @ K.swapaxes(1, 2) / (d // h) ** 0.5)
        e = np.exp(s - s.max(-1, keepdims=True))
        return linear((e / e.sum(-1, keepdims=True) @ V).transpose(1, 0, 2).reshape(T, d), k + "ra")

    x, i = tu[ids] + p["vt.weight"][:T], 0  #: Embedding của token cộng embedding của vị trí.
    while (k := f"khoi.{i}.") + "ra.weight" in p:  #: Còn thấy trọng số của khối thứ `i` thì còn chạy. Nhờ vậy không cần báo trước số khối.
        x = x + chu_y(norm(x, k + "n1"), k)  #: Trao đổi.
        x = x + linear(np.maximum(linear(norm(x, k + "n2"), k + "len"), 0), k + "xuong")  #: Tự suy nghĩ: phình ra, ReLU, thu lại.
        i += 1
    return norm(x, "n") @ tu.T  #: So vector cuối với embedding của **mọi** token, ra điểm cho từng token.
