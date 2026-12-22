import numpy as np

def train_softmax(X, y, k, lr=0.5, buoc=1500):
    W, b, Y, n = np.zeros((X.shape[1], k)), np.zeros(k), np.eye(k)[y], len(X)
    for _ in range(buoc):
        Z = X @ W + b
        E = np.exp(Z - Z.max(axis=1, keepdims=True))
        G = E / E.sum(axis=1, keepdims=True) - Y
        W -= lr * X.T @ G / n
        b -= lr * G.mean(axis=0)
    return W, b
