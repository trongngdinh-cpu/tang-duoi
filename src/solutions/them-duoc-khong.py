import numpy as np

def loc(ds):
    truc, giu = [], []
    for i, v in enumerate(ds):
        v = np.array(v, dtype=float)
        for t in truc:
            v = v - (v @ t) * t  #: Trừ hết những gì các hướng cũ đã nói được.
        n = np.linalg.norm(v)
        if n > 1e-9:  #: Còn dư một chút là vector này có đem tới điều mới, giữ lại.
            truc.append(v / n)
            giu.append(i)
    return giu
