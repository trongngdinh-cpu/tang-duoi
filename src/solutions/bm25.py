from collections import Counter
from math import log

def bm25(kho, hoi, k1=1.5, b=0.75):
    if not kho:
        return []
    N, tb = len(kho), sum(map(len, kho)) / len(kho)
    df = Counter(t for v in kho for t in set(v))
    ra = []
    for v in kho:
        c, d = Counter(v), 0.0
        for t in hoi:
            if c[t]:
                idf = log(1 + (N - df[t] + 0.5) / (df[t] + 0.5))
                d += idf * c[t] * (k1 + 1) / (c[t] + k1 * (1 - b + b * len(v) / tb))
        ra.append(d)
    return ra
