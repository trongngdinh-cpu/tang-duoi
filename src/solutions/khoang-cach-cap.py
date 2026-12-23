import numpy as np

def khoang_cach(A, B):
    A, B = np.asarray(A, dtype=float), np.asarray(B, dtype=float)
    return np.sqrt(((A[:, None, :] - B[None, :, :]) ** 2).sum(axis=-1))  #: Chèn thêm một trục để A thành `(m, 1, d)`, B thành `(1, n, d)`. Broadcasting tự ghép mọi cặp, cộng theo trục cuối thì còn `(m, n)`.
