import numpy as np

def thu_ve(g, shape):
    g = g.sum(axis=tuple(range(g.ndim - len(shape))))  #: Trục được broadcasting thêm vào phía trước thì cộng lại cho mất đi.
    for i, s in enumerate(shape):
        if s == 1 and g.shape[i] != 1:  #: Trục có cỡ 1 đã được dùng lại nhiều lần, nên gradient của nó là **tổng** của mọi lần dùng.
            g = g.sum(axis=i, keepdims=True)
    return g
