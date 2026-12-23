import numpy as np

def nguoc(x, K, G):
    dx, dK, k = np.zeros_like(x), np.zeros_like(K), K.shape[-1]
    for i in range(G.shape[1]):
        for j in range(G.shape[2]):
            g = G[:, i, j]
            dK += g[:, None, None, None] * x[:, i:i + k, j:j + k]  #: Cùng một kernel được dùng ở mọi vị trí, nên gradient của nó cộng dồn qua mọi vị trí.
            dx[:, i:i + k, j:j + k] += np.tensordot(g, K, axes=1)  #: Mỗi điểm ảnh trả lại cho đúng vùng mà nó đã nhìn vào.
    return dx, dK
