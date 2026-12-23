import numpy as np

def bo_thu(khau, chay, cau, hat=0, lan=1000):
    cau = list(cau)
    do = lambda bat: np.array([chay(bat, c) for c in cau], float).T
    tron = lambda x: round(float(x), 3) + 0.0
    diem, giay = do(set(khau))
    bang = []
    for i, t in enumerate(khau):
        d2, g2 = do(set(khau) - {t})  #: Tắt đúng một khâu, giữ nguyên phần còn lại.
        d = diem - d2
        m = d[np.random.default_rng(hat).integers(0, len(d), (lan, len(d)))].mean(axis=1)  #: Bốc lại nhiều lần để biết mức tụt có chắc không.
        a, b = np.percentile(m, [2.5, 97.5])
        cham = float((giay - g2).mean())
        kl = "giu" if a > 1e-12 else "dang hai" if b < -1e-12 else "bo duoc" if cham > 0 else "tuy"  #: Bỏ mà điểm không đổi, lại nhanh hơn, thì khâu đó đang ngồi không.
        bang.append((-float(d.mean()), i, (t, tron(d.mean()), (tron(a), tron(b)), tron(cham), kl)))
    return {"du": (tron(diem.mean()), tron(giay.mean())), "bang": [x[2] for x in sorted(bang)]}
