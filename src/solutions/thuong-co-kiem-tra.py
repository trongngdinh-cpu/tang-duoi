import numpy as np

def reinforce(z, dung, buoc, lr, lo, r):
    z, K, tb = z.astype(float).copy(), len(z), []
    for _ in range(buoc):
        p = np.exp(z - z.max())
        p /= p.sum()
        ids = r.choice(K, lo, p=p)
        t = np.array([float(dung(i)) for i in ids])
        tb.append(float(t.mean()))
        z += lr * ((t - t.mean())[:, None] * (np.eye(K)[ids] - p)).mean(axis=0)
    return z, tb
