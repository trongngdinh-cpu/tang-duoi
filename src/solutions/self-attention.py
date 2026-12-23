import numpy as np

def attention(X, Wq, Wk, Wv, nhan_qua=True):
    Q, K, V = X @ Wq, X @ Wk, X @ Wv  #: Ba phép chiếu của cùng một câu.
    s = Q @ K.swapaxes(-1, -2) / K.shape[-1] ** 0.5  #: `swapaxes(-1, -2)` chuyển vị hai chiều cuối, nên hàm chạy được cả khi có thêm chiều batch.
    if nhan_qua:
        s = np.where(np.triu(np.ones(s.shape[-2:], bool), 1), -np.inf, s)  #: `triu(..., 1)` là phần nằm trên đường chéo, tức là tương lai. Đặt âm vô cùng thì softmax ra 0.
    e = np.exp(s - s.max(axis=-1, keepdims=True))  #: Softmax theo hàng, có trừ max.
    a = e / e.sum(axis=-1, keepdims=True)
    return a @ V, a  #: Trả cả bảng chú ý để còn vẽ ra xem.
