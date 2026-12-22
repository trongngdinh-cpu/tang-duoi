import numpy as np

def hon(that, moi, cu, lan=2000, hat=0):
    that, moi, cu = (np.asarray(x, dtype=float) for x in (that, moi, cu))
    d = np.abs(that - cu) - np.abs(that - moi)
    r, n = np.random.default_rng(hat), len(d)
    a, b = np.percentile(d[r.integers(0, n, (lan, n))].mean(axis=1), [2.5, 97.5])
    kl = "tốt hơn" if a > 0 else "tệ hơn" if b < 0 else "chưa rõ"
    return {"giam": float(d.mean()), "khoang": (float(a), float(b)), "ket_luan": kl}
