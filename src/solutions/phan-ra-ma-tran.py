import numpy as np

def hoc(u, p, diem, so_nguoi, so_phim, d=4, buoc=2000, hat=0):
    r, tb = np.random.default_rng(hat), diem.mean()
    U, P = r.normal(0, 0.1, (so_nguoi, d)), r.normal(0, 0.1, (so_phim, d))
    bu, bp = np.zeros(so_nguoi), np.zeros(so_phim)
    nu, np_ = np.maximum(np.bincount(u, minlength=so_nguoi), 1), np.maximum(np.bincount(p, minlength=so_phim), 1)
    du_doan = lambda u, p: tb + bu[u] + bp[p] + (U[u] * P[p]).sum(axis=1)  #: Điểm đoán gồm trung bình chung, người này dễ hay khó tính, phim này hay hay dở, rồi mới tới độ hợp nhau.
    for _ in range(buoc):
        e = du_doan(u, p) - diem
        gU, gP = np.zeros_like(U), np.zeros_like(P)
        np.add.at(gU, u, e[:, None] * P[p])  #: `np.add.at` cộng dồn đúng khi một người xuất hiện nhiều lần. Viết `gU[u] += ...` thì chỉ giữ lần cuối.
        np.add.at(gP, p, e[:, None] * U[u])
        bu -= 0.2 * (np.bincount(u, e, so_nguoi) / nu + 0.02 * bu)
        bp -= 0.2 * (np.bincount(p, e, so_phim) / np_ + 0.02 * bp)
        U -= 0.2 * (gU / nu[:, None] + 0.03 * U)  #: Phần cộng thêm `0.03 * U` giữ vector nhỏ, vì mỗi người chỉ chấm vài phim nên rất dễ học vẹt.
        P -= 0.2 * (gP / np_[:, None] + 0.03 * P)
    return du_doan
