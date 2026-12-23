from collections import Counter

def kappa(a, b):
    n = len(a)
    if not n or n != len(b):
        raise ValueError("cần hai list cùng độ dài, khác rỗng")
    x, y = Counter(a), Counter(b)
    po = sum(p == q for p, q in zip(a, b)) / n
    pe = sum(x[k] * y[k] for k in x) / n ** 2  #: Hai người gật bừa cũng trùng nhau chừng này.
    return 1.0 if pe == 1 else round((po - pe) / (1 - pe), 3)  #: Phần đồng ý **vượt quá** may rủi, chia cho phần có thể vượt được.
