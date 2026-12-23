import numpy as np

def khop(x, y, lr=0.1, buoc=2000):
    x, y = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
    m, s = x.mean(), x.std()
    if s == 0:
        return 0.0, float(y.mean())
    z, p, q = (x - m) / s, 0.0, 0.0  #: Chuẩn hóa x trước, để hai tham số có độ dốc ngang nhau và cùng một learning rate dùng được cho cả hai.
    for _ in range(buoc):
        e = p * z + q - y
        p -= lr * 2 * (e * z).mean()
        q -= lr * 2 * e.mean()
    return float(p / s), float(q - p * m / s)  #: Đổi hai tham số về thang đo cũ, vì người dùng đưa x chưa chuẩn hóa.
