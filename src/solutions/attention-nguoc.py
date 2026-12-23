import numpy as np

def nguoc(Q, K, V, G):
    c = Q.shape[1] ** 0.5
    s = Q @ K.T / c
    e = np.exp(s - s.max(axis=1, keepdims=True))
    A = e / e.sum(axis=1, keepdims=True)
    dA = G @ V.T
    dS = A * (dA - (A * dA).sum(axis=1, keepdims=True))
    return dS @ K / c, dS.T @ Q / c, A.T @ G
