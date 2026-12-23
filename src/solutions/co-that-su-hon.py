import numpy as np

def hon(that, moi, cu, lan=2000, hat=0):
    that, moi, cu = (np.asarray(x, dtype=float) for x in (that, moi, cu))
    d = np.abs(that - cu) - np.abs(that - moi)  #: Mỗi dòng: mô hình mới giảm được bao nhiêu sai số. So theo từng cặp thì dòng khó của bên này cũng là dòng khó của bên kia.
    r, n = np.random.default_rng(hat), len(d)
    a, b = np.percentile(d[r.integers(0, n, (lan, n))].mean(axis=1), [2.5, 97.5])  #: Bốc lại dữ liệu 2 000 lần để xem mức cải thiện dao động cỡ nào.
    kl = "tốt hơn" if a > 0 else "tệ hơn" if b < 0 else "chưa rõ"  #: Cả khoảng nằm trên 0 mới dám nói là tốt hơn. Khoảng chứa 0 thì chưa biết.
    return {"giam": float(d.mean()), "khoang": (float(a), float(b)), "ket_luan": kl}
