import random
from collections import defaultdict

def chia(mau, ti_le, hat=0):
    cha = list(range(len(mau)))

    def goc(x):
        while cha[x] != x:
            cha[x] = cha[cha[x]]
            x = cha[x]
        return x

    dau = {}
    for i, m in enumerate(mau):
        for k in ("nguoi", "chu_de"):
            if m[k] is not None:
                cha[goc(i)] = goc(dau.setdefault((k, m[k]), i))
    nhom = defaultdict(list)
    for i in range(len(mau)):
        nhom[goc(i)].append(i)
    ds, val = list(nhom.values()), []
    random.Random(hat).shuffle(ds)
    for n in ds:
        if len(val) + len(n) <= ti_le * len(mau):
            val += n
    return sorted(set(range(len(mau))) - set(val)), sorted(val)
