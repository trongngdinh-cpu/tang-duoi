import numpy as np

def nguong(w, bit, n=100):
    q, lon, tot, goc = 2 ** (bit - 1) - 1, np.abs(w).max(), None, None
    for i in range(n, 0, -1):
        c = lon * i / n
        s = c / q
        e = float(((np.clip(np.round(w / s), -q, q) * s - w) ** 2).mean())
        if goc is None:
            goc = e
        if tot is None or e < tot[1]:
            tot = (float(c), e)
    return *tot, goc
