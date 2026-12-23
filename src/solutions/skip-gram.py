import numpy as np

def skip_gram(U, V, c, o, gia):
    ids = np.concatenate([[o], gia]).astype(int)  #: Gộp từ thật và các từ giả lại để tính một lần. Từ thật đứng đầu.
    y = np.zeros(len(ids))
    y[0] = 1  #: Nhãn: 1 cho cặp thật, 0 cho cặp giả.
    s = V[ids] @ U[c]  #: Điểm của từng cặp là dot product.
    loss = float(np.logaddexp(0, np.where(y == 1, -s, s)).sum())  #: $-\log \sigma(s)$ viết bằng `logaddexp` để không tràn. Cặp giả thì đổi dấu điểm.
    g = 1 / (1 + np.exp(-np.clip(s, -500, 500))) - y  #: Xác suất trừ nhãn: gradient theo điểm, y như logistic regression.
    dU, dV = np.zeros_like(U), np.zeros_like(V)
    dU[c] = g @ V[ids]  #: Vector của từ giữa nhận tổng từ mọi cặp.
    np.add.at(dV, ids, g[:, None] * U[c])  #: Các từ giả có thể trùng nhau, nên phải cộng dồn đúng cách.
    return loss, dU, dV
