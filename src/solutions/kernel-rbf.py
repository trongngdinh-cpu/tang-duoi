import numpy as np

def kernel_perceptron(X, y, gamma, luot=20):
    K = lambda A, B: np.exp(-gamma * ((A[:, None] - B[None]) ** 2).sum(axis=-1))
    G, a = K(X, X), np.zeros(len(X))
    for _ in range(luot):
        sai = 0
        for i in range(len(X)):
            if y[i] * ((a * y) @ G[i]) <= 0:
                a[i] += 1
                sai += 1
        if not sai:
            break
    return lambda Q: np.where(K(Q, X) @ (a * y) >= 0, 1, -1)
