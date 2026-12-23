import numpy as np

def nen(W, bit=8):
    if not 2 <= bit <= 8 or not np.isfinite(W).all():  #: Có `nan` hay `inf` thì hệ số hỏng, cả hàng hỏng theo. Báo ngay.
        raise ValueError("bit từ 2 tới 8, W không được có nan hay inf")
    q = 2 ** (bit - 1) - 1  #: Số nguyên lớn nhất: 8 bit là 127.
    s = np.abs(W).max(axis=1, keepdims=True) / q  #: Mỗi hàng một hệ số.
    s = np.where(s == 0, 1, s)  #: Hàng toàn số 0 thì hệ số là 0, chia không được. Đổi thành 1.
    return np.clip(np.round(W / s), -q, q).astype(np.int8), s.astype(np.float32)  #: Chia, làm tròn, kẹp cho chắc, rồi cất vào kiểu 8 bit.
