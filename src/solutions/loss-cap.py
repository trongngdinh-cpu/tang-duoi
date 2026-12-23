import numpy as np

def loss(Q, D, t=0.05):
    n = len(Q)
    dq, dd = np.linalg.norm(Q, axis=1, keepdims=True), np.linalg.norm(D, axis=1, keepdims=True)
    U, V, I = Q / dq, D / dd, np.eye(n)
    S = U @ V.T / t

    def lsm(S):
        S = S - S.max(axis=1, keepdims=True)
        return S - np.log(np.exp(S).sum(axis=1, keepdims=True))

    a, b = lsm(S), lsm(S.T)
    L = -(np.trace(a) + np.trace(b)) / (2 * n)
    G = ((np.exp(a) - I) + (np.exp(b) - I).T) / (2 * n)
    gu, gv = G @ V / t, G.T @ U / t
    return float(L), (gu - U * (gu * U).sum(axis=1, keepdims=True)) / dq, (gv - V * (gv * V).sum(axis=1, keepdims=True)) / dd
