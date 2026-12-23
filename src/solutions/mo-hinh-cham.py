import numpy as np

def cham(n, tran, lam=0.01, buoc=2000):
    w, l = np.array(tran).T
    r = np.zeros(n)
    for _ in range(buoc):
        g = 1 / (1 + np.exp(r[w] - r[l])) / len(w)  #: Người chấm thích bên thắng, vậy mà điểm đang nói ngược lại thì phải sửa nhiều.
        d = 2 * lam * r
        np.add.at(d, w, -g)  #: `np.add.at` vì một câu trả lời có thể đấu nhiều trận.
        np.add.at(d, l, g)
        r -= d
    return [round(float(v), 2) for v in r - r.mean()]  #: Chỉ **hiệu** hai điểm có nghĩa, nên dời cho trung bình bằng 0.
