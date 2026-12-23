import numpy as np

def softmax(z):
    z = np.asarray(z, dtype=float)
    e = np.exp(z - z.max(axis=1, keepdims=True))  #: Trừ số lớn nhất để `exp` không bị tràn. Kết quả không đổi, vì tử và mẫu cùng chia cho một số.
    return e / e.sum(axis=1, keepdims=True)  #: `keepdims=True` giữ lại trục để tổng có shape `(hàng, 1)`, nhờ vậy phép chia khớp từng hàng.
