import numpy as np

def xuoi(x, khoi, p_cuoi, train, r):
    for i, F in enumerate(khoi):
        p = p_cuoi * (i + 1) / len(khoi)  #: Khối càng sâu càng dễ bị bỏ, vì các khối đầu quan trọng hơn.
        giu = (r.random((len(x), 1)) >= p) / (1 - p) if train else 1.0  #: Chia cho `1 - p` lúc train, để lúc chạy thật không phải chỉnh gì.
        x = x + F(x) * giu
    return x
