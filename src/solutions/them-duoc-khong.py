import numpy as np

def loc(ds):
    truc, giu = [], []
    for i, v in enumerate(ds):
        v = np.array(v, dtype=float)
        for t in truc:
            v = v - (v @ t) * t
        n = np.linalg.norm(v)
        if n > 1e-9:
            truc.append(v / n)
            giu.append(i)
    return giu
