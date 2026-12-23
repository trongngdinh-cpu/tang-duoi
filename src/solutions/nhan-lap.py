import numpy as np

def huong_chinh(A, lan=1000):
    A = np.asarray(A, dtype=float)
    v = np.ones(len(A)) / len(A) ** 0.5  #: Hướng bắt đầu bất kỳ, chuẩn hóa về độ dài 1.
    for _ in range(lan):
        w = A @ v  #: Nhân một lần.
        moi = w / np.linalg.norm(w)  #: Chuẩn hóa lại, nếu không các số to lên tới tràn.
        xong = np.linalg.norm(moi - v) < 1e-12  #: Hướng gần như không đổi nữa.
        v = moi
        if xong:
            break
    if v[np.argmax(np.abs(v))] < 0:  #: $v$ và $-v$ đều là vector riêng. Chọn dấu cố định để kết quả luôn như nhau.
        v = -v
    return float(v @ A @ v), v  #: Vì $Av = \lambda v$ và $v$ dài 1, nên $v \cdot Av = \lambda$.
