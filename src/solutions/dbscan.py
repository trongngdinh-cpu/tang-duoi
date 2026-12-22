import numpy as np

def dbscan(X, eps, it_nhat):
    D = np.sqrt(((X[:, None] - X[None]) ** 2).sum(-1))
    gan = [np.flatnonzero(h <= eps) for h in D]
    nhan, c = [-1] * len(X), 0
    for i in range(len(X)):
        if nhan[i] != -1 or len(gan[i]) < it_nhat:
            continue
        nhan[i], chong = c, [i]
        while chong:
            u = chong.pop()
            if len(gan[u]) < it_nhat:
                continue
            for v in gan[u]:
                if nhan[v] == -1:
                    nhan[v] = c
                    chong.append(int(v))
        c += 1
    return nhan
