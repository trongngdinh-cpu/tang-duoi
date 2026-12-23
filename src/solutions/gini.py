import math
from collections import Counter

def do_lan(y):
    p = [v / len(y) for v in Counter(y).values()]
    return (1 - sum(q * q for q in p) if p else 0.0), sum(-q * math.log2(q) for q in p) + 0.0  #: Gini là xác suất hai mẫu bốc ngẫu nhiên khác lớp nhau. Nhóm toàn một lớp thì cả hai số đều bằng 0.
