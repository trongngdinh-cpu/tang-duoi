import numpy as np

def nguoc(Q, K, V, G):
    c = Q.shape[1] ** 0.5
    s = Q @ K.T / c
    e = np.exp(s - s.max(axis=1, keepdims=True))
    A = e / e.sum(axis=1, keepdims=True)
    dA = G @ V.T  #: `A @ V` nên gradient về `A` nhân với V chuyển vị.
    dS = A * (dA - (A * dA).sum(axis=1, keepdims=True))  #: Đi ngược qua softmax, từng hàng một.
    return dS @ K / c, dS.T @ Q / c, A.T @ G  #: Điểm được tính từ cả Q lẫn K nên cả hai cùng nhận gradient.
