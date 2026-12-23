import numpy as np

def mmr(q, D, k, lam=0.5):
    s, gan, chon, da = D @ q, np.full(len(D), -np.inf), [], np.zeros(len(D), bool)
    for _ in range(min(k, len(D))):
        phat = gan if chon else np.zeros(len(D))
        i = int(np.argmax(np.where(da, -np.inf, lam * s - (1 - lam) * phat)))
        chon.append(i)
        da[i] = True
        gan = np.maximum(gan, D @ D[i])
    return chon
