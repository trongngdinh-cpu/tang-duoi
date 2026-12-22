import numpy as np

def dang_ngo(X, y, ten, nguong=0.98):
    n, ra = len(y), []
    for j, t in enumerate(ten):
        tt = np.argsort(X[:, j], kind="stable")
        v, nhan = X[tt, j], np.asarray(y)[tt]
        mot_trai = np.r_[0, np.cumsum(nhan)]
        k = np.arange(n + 1)
        dung = (k - mot_trai) + (mot_trai[-1] - mot_trai)
        cat = np.r_[True, v[1:] != v[:-1], True]
        cao = float(np.maximum(dung, n - dung)[cat].max() / n)
        if cao >= nguong:
            ra.append((t, cao))
    return sorted(ra, key=lambda p: -p[1])
