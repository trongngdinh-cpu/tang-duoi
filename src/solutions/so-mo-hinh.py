import math
import numpy as np

def so(a, b, lan=2000, hat=0):
    d = np.asarray(b, float) - np.asarray(a, float)  #: So từng câu hỏi một, không so hai con số trung bình.
    n, chenh = len(d), float(d.mean())
    m = d[np.random.default_rng(hat).integers(0, n, (lan, n))].mean(axis=1)
    duoi, tren = (float(x) for x in np.percentile(m, [2.5, 97.5]))
    kl = "b tot hon" if duoi > 0 else "a tot hon" if tren < 0 else "chua ro"  #: Khoảng chứa 0 thì chưa đủ để kết luận.
    can = math.ceil((1.96 * float(d.std(ddof=1)) / chenh) ** 2) if kl == "chua ro" and chenh else None  #: Ước lượng cần bao nhiêu câu hỏi mới phân biệt được mức chênh này.
    return {"chenh": round(chenh, 4), "khoang": (round(duoi, 4), round(tren, 4)), "ket_luan": kl, "can_them": can}
