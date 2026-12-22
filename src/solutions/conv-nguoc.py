import numpy as np

def nguoc(x, K, G):
    dx, dK, k = np.zeros_like(x), np.zeros_like(K), K.shape[-1]
    for i in range(G.shape[1]):
        for j in range(G.shape[2]):
            g = G[:, i, j]
            dK += g[:, None, None, None] * x[:, i:i + k, j:j + k]
            dx[:, i:i + k, j:j + k] += np.tensordot(g, K, axes=1)
    return dx, dK
