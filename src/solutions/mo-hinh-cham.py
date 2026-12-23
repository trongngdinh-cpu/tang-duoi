import numpy as np

def cham(n, tran, lam=0.01, buoc=2000):
    w, l = np.array(tran).T
    r = np.zeros(n)
    for _ in range(buoc):
        g = 1 / (1 + np.exp(r[w] - r[l])) / len(w)
        d = 2 * lam * r
        np.add.at(d, w, -g)
        np.add.at(d, l, g)
        r -= d
    return [round(float(v), 2) for v in r - r.mean()]
