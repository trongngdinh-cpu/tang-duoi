import numpy as np

def conv2d(x, K, b, buoc=1, vien=0):
    C_ra, C_vao, k, _ = K.shape
    if x.shape[0] != C_vao:
        raise ValueError(f"ảnh có {x.shape[0]} kênh, bộ lọc cần {C_vao}")
    x = np.pad(x, ((0, 0), (vien, vien), (vien, vien)))
    H, W = (x.shape[1] - k) // buoc + 1, (x.shape[2] - k) // buoc + 1
    ra = np.empty((C_ra, H, W))
    for i in range(H):
        for j in range(W):
            o = x[:, i * buoc:i * buoc + k, j * buoc:j * buoc + k]
            ra[:, i, j] = (o * K).sum(axis=(1, 2, 3)) + b
    return ra
