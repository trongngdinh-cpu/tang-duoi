import numpy as np

def tim(D, q, k):
    D, q = np.asarray(D, dtype=float), np.asarray(q, dtype=float)
    n = np.linalg.norm(D, axis=1) * np.linalg.norm(q)
    diem = D @ q / np.where(n == 0, 1, n)
    return [(int(i), float(diem[i])) for i in np.argsort(-diem, kind="stable")[:k]]
