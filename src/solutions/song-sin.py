import numpy as np

def bang(T, d):
    g = np.arange(T)[:, None] * 10000.0 ** (-np.arange(0, d, 2) / d)  #: Mỗi cặp cột là một kim đồng hồ quay với tốc độ riêng, từ rất nhanh tới rất chậm.
    P = np.empty((T, d))
    P[:, ::2], P[:, 1::2] = np.sin(g), np.cos(g)  #: Có cả sin và cos thì dịch đi vài vị trí chỉ là một phép quay, model dễ học khoảng cách.
    return P
