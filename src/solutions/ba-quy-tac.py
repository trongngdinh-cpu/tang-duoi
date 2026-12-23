import numpy as np

def chia(phep, a, b, d):
    if phep == "+":
        return d, d  #: Phép cộng chia nguyên gradient cho cả hai bên.
    if phep == "*":
        return d * b, d * a  #: Phép nhân đổi chéo: bên này nhận giá trị của bên kia.
    if phep == "max":
        return np.where(a >= b, d, 0), np.where(a >= b, 0, d)  #: `max` chỉ trả gradient cho bên thắng, bên thua không ảnh hưởng gì tới kết quả.
    return d @ b.T, a.T @ d  #: Với ma trận thì shape tự chỉ đường: gradient của `a` phải cùng shape với `a`.
