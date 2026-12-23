import math
from collections import Counter

def tu_manh(cau, y, lop, k):
    A, B = Counter(), Counter()
    for s, c in zip(cau, y):
        (A if c == lop else B).update(s.split())
    tu = set(A) | set(B)
    ma, mb = sum(A.values()) + len(tu), sum(B.values()) + len(tu)
    diem = lambda t: math.log((A[t] + 1) / ma) - math.log((B[t] + 1) / mb)  #: So tỉ lệ xuất hiện ở hai bên, không so số lần. Từ như "là" có nhiều ở cả hai bên nên điểm gần bằng 0.
    return sorted(tu, key=lambda t: (-diem(t), t))[:k]
