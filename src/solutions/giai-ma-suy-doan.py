import numpy as np

def kiem(nhap, q, p, r):
    ra = []
    for i, t in enumerate(nhap):
        if r.random() >= p[i][t] / q[i][t]:
            du = np.maximum(p[i] - q[i], 0)
            return ra + [r.choice(len(du), p=du / du.sum())]
        ra.append(t)
    return ra + [r.choice(len(p[-1]), p=p[-1])]
