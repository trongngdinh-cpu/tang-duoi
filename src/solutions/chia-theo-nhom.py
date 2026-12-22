import random
from collections import Counter

def chia(nhom, ti_le, hat=0):
    dem = Counter(nhom)
    if len(dem) < 2:
        raise ValueError("cần ít nhất hai nhóm để chia")
    ten = sorted(dem)
    random.Random(hat).shuffle(ten)
    test, so = set(), 0
    for t in ten[:-1]:
        if so >= ti_le * len(nhom):
            break
        test.add(t)
        so += dem[t]
    return [i for i, g in enumerate(nhom) if g not in test], [i for i, g in enumerate(nhom) if g in test]
