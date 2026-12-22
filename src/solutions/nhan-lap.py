import numpy as np

def huong_chinh(A, lan=1000):
    A = np.asarray(A, dtype=float)
    v = np.ones(len(A)) / len(A) ** 0.5
    for _ in range(lan):
        w = A @ v
        moi = w / np.linalg.norm(w)
        xong = np.linalg.norm(moi - v) < 1e-12
        v = moi
        if xong:
            break
    if v[np.argmax(np.abs(v))] < 0:
        v = -v
    return float(v @ A @ v), v
