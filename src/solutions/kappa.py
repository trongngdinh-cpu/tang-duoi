from collections import Counter

def kappa(a, b):
    n = len(a)
    if not n or n != len(b):
        raise ValueError("cần hai list cùng độ dài, khác rỗng")
    x, y = Counter(a), Counter(b)
    po = sum(p == q for p, q in zip(a, b)) / n
    pe = sum(x[k] * y[k] for k in x) / n ** 2
    return 1.0 if pe == 1 else round((po - pe) / (1 - pe), 3)
