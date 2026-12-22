import numpy as np

def truc(ds):
    Q = []
    for v in np.asarray(ds, dtype=float):
        for t in Q:
            v = v - (v @ t) * t
        n = np.linalg.norm(v)
        if n > 1e-9:
            Q.append(v / n)
    return np.array(Q)
