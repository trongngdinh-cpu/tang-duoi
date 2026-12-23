import numpy as np

def tim(D, q, k):
    D, q = np.asarray(D, dtype=float), np.asarray(q, dtype=float)
    n = np.linalg.norm(D, axis=1) * np.linalg.norm(q)
    diem = D @ q / np.where(n == 0, 1, n)  #: Một phép nhân ma trận tính điểm cho mọi tài liệu. Độ dài bằng 0 thì chia cho 1 để không ra `nan`.
    return [(int(i), float(diem[i])) for i in np.argsort(-diem, kind="stable")[:k]]  #: Đổi dấu để `argsort` xếp từ lớn tới nhỏ.
