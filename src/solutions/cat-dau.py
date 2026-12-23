import numpy as np

def xep_dau(chay, h, X, y):
    dung = lambda bat: float((chay(X, bat) == y).mean())
    goc, ra = dung(np.ones(h)), []
    for i in range(h):
        bat = np.ones(h)
        bat[i] = 0
        ra.append((i, round(goc - dung(bat), 4)))
    return sorted(ra, key=lambda x: (-x[1], x[0]))
