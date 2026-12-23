import math
from statistics import NormalDist

def co_mau(p1, chenh, luc=0.8, alpha=0.05, trung=None):
    p2 = p1 + chenh
    if chenh == 0 or not -1e-12 <= p2 <= 1 + 1e-12:
        raise ValueError("mức chênh không hợp lệ")
    za, zb = NormalDist().inv_cdf(1 - alpha / 2), NormalDist().inv_cdf(luc)
    if trung is None:
        n = (za + zb) ** 2 * (p1 * (1 - p1) + p2 * (1 - p2)) / chenh ** 2
    else:
        d = 1 - trung
        if d < abs(chenh) - 1e-12:
            raise ValueError("hai bên trùng nhau quá nhiều so với mức chênh")
        n = (za * math.sqrt(d) + zb * math.sqrt(max(0.0, d - chenh ** 2))) ** 2 / chenh ** 2
    return math.ceil(n - 1e-9)
