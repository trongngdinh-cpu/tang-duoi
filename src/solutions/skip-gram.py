import numpy as np

def skip_gram(U, V, c, o, gia):
    ids = np.concatenate([[o], gia]).astype(int)
    y = np.zeros(len(ids))
    y[0] = 1
    s = V[ids] @ U[c]
    loss = float(np.logaddexp(0, np.where(y == 1, -s, s)).sum())
    g = 1 / (1 + np.exp(-np.clip(s, -500, 500))) - y
    dU, dV = np.zeros_like(U), np.zeros_like(V)
    dU[c] = g @ V[ids]
    np.add.at(dV, ids, g[:, None] * U[c])
    return loss, dU, dV
