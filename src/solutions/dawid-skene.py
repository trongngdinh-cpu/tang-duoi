import math
from collections import Counter

def gop(nhan, vong=30):
    K = sorted({l for _, _, l in nhan})
    vi, m = {k: i for i, k in enumerate(K)}, len(K)
    cau, nguoi = {}, {}
    for c, u, l in nhan:
        cau.setdefault(c, []).append((u, vi[l]))
        nguoi.setdefault(u, []).append((c, vi[l]))
    T = {}
    for c, ds in cau.items():
        d = Counter(l for _, l in ds)
        T[c] = [d[k] / len(ds) for k in range(m)]  #: Bắt đầu bằng cách đếm phiếu, ai cũng như ai.

    def buoc_m():
        P = [sum(t[k] for t in T.values()) / len(T) for k in range(m)]
        C = {}
        for u, ds in nguoi.items():
            bang = [[0.01] * m for _ in range(m)]
            for c, l in ds:
                for k in range(m):
                    bang[k][l] += T[c][k]  #: Từ đáp án đang đoán, tính xem mỗi người hay nhầm lớp nào thành lớp nào.
            C[u] = [[x / sum(h) for x in h] for h in bang]
        return P, C

    for _ in range(vong):
        P, C = buoc_m()
        for c, ds in cau.items():
            lg = [math.log(max(P[k], 1e-300)) + sum(math.log(C[u][k][l]) for u, l in ds) for k in range(m)]  #: Rồi từ độ tin của từng người, đoán lại đáp án. Lặp đi lặp lại, hai bên sửa cho nhau.
            e = [math.exp(x - max(lg)) for x in lg]
            T[c] = [x / sum(e) for x in e]
    P, C = buoc_m()
    return {c: K[max(range(m), key=lambda k: t[k])] for c, t in T.items()}, {u: round(sum(P[k] * C[u][k][k] for k in range(m)), 3) for u in nguoi}
