import numpy as np

def dang_ngo(X, y, ten, nguong=0.98):
    n, ra = len(y), []
    for j, t in enumerate(ten):
        tt = np.argsort(X[:, j], kind="stable")
        v, nhan = X[tt, j], np.asarray(y)[tt]
        mot_trai = np.r_[0, np.cumsum(nhan)]
        k = np.arange(n + 1)
        dung = (k - mot_trai) + (mot_trai[-1] - mot_trai)  #: Thử mọi chỗ cắt cùng lúc: bên trái đoán 0, bên phải đoán 1, đúng được bao nhiêu.
        cat = np.r_[True, v[1:] != v[:-1], True]  #: Không được cắt giữa hai giá trị bằng nhau.
        cao = float(np.maximum(dung, n - dung)[cat].max() / n)  #: Lấy cả chiều đoán ngược lại. Một cột đơn lẻ mà đoán đúng 98% thì gần như chắc chắn là đáp án bị lọt vào.
        if cao >= nguong:
            ra.append((t, cao))
    return sorted(ra, key=lambda p: -p[1])
