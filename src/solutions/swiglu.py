import numpy as np

def swiglu(x, W1, W2, W3, G=None):
    z, b = x @ W1, x @ W2
    s = 1 / (1 + np.exp(-np.clip(z, -500, 500)))
    a = z * s
    if G is None:
        return (a * b) @ W3  #: Một nhánh mang nội dung, nhánh kia làm cổng: nhân hai nhánh với nhau.
    dh = G @ W3.T
    dz, db = dh * b * (s + z * s * (1 - s)), dh * a  #: Phép nhân nên gradient đổi chéo, nhánh này nhận giá trị của nhánh kia.
    return dz @ W1.T + db @ W2.T, x.T @ dz, x.T @ db, (a * b).T @ G
