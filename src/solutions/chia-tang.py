import random

def chon(log, tang, n, it_nhat=5, nhan=None, hat=0):
    nhom, nhan = {}, nhan or {}
    for i, c in enumerate(log):
        nhom.setdefault(tang(c), []).append(i)
    so = {t: min(it_nhat, len(ds)) for t, ds in nhom.items()}
    if sum(so.values()) > n:
        raise ValueError(f"{n} câu không đủ cho {len(nhom)} tầng, mỗi tầng {it_nhat}")
    ten = sorted(nhom, key=str)
    while sum(so.values()) < n:
        con = [t for t in ten if so[t] < len(nhom[t])]
        if not con:
            break
        so[max(con, key=lambda t: len(nhom[t]) * nhan.get(t, 1) / (so[t] + 1))] += 1
    ra = []
    for t, ds in nhom.items():
        if so[t]:
            w = len(ds) / len(log) / so[t]
            ra += [(i, w) for i in random.Random(f"{hat}-{t}").sample(ds, so[t])]
    return sorted(ra)


def diem(chon, dung):
    return round(sum(w * dung[i] for i, w in chon), 4)
