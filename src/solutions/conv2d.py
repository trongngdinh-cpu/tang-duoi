import numpy as np

def conv2d(x, K, b, buoc=1, vien=0):
    C_ra, C_vao, k, _ = K.shape  #: `K` có bốn chiều: số bộ lọc, số kênh vào, cao, rộng.
    if x.shape[0] != C_vao:
        raise ValueError(f"ảnh có {x.shape[0]} kênh, bộ lọc cần {C_vao}")
    x = np.pad(x, ((0, 0), (vien, vien), (vien, vien)))  #: Thêm viền 0 cho chiều cao và rộng. Chiều kênh thì không.
    H, W = (x.shape[1] - k) // buoc + 1, (x.shape[2] - k) // buoc + 1  #: Công thức kích thước đầu ra. Viền đã cộng vào shape rồi nên không cần $2p$ nữa.
    ra = np.empty((C_ra, H, W))
    for i in range(H):
        for j in range(W):
            o = x[:, i * buoc:i * buoc + k, j * buoc:j * buoc + k]  #: Cắt ô cửa: mọi kênh, `k` hàng, `k` cột.
            ra[:, i, j] = (o * K).sum(axis=(1, 2, 3)) + b  #: Broadcasting: một ô cửa so với **mọi** bộ lọc cùng lúc. Cộng theo kênh, cao, rộng thì còn một số cho mỗi bộ lọc.
    return ra
