import numpy as np

def weat(E, X, Y, A, B):
    N = {k: v / np.linalg.norm(v) for k, v in E.items()}
    a, b = np.array([N[k] for k in A]), np.array([N[k] for k in B])
    s = lambda ds: np.array([(a @ N[w]).mean() - (b @ N[w]).mean() for w in ds])  #: Từ này gần nhóm A hơn hay nhóm B hơn.
    x, y = s(X), s(Y)
    lech = np.std(np.concatenate([x, y]), ddof=1)
    return round(float((x.mean() - y.mean()) / lech), 3) if lech > 1e-12 else 0.0  #: Chia cho độ lệch chuẩn để con số không phụ thuộc vào thang đo. Gần 0 là không lệch về bên nào.
