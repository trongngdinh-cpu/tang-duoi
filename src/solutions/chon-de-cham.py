import random

def chon(luot, ngan_sach, nghi, hat=0):
    rng, ds = random.Random(hat), []
    for l in luot:
        dau, w = [], 1
        for ten, (f, he_so) in nghi.items():
            if f(l):
                dau.append(ten)
                w *= he_so
        ds.append((rng.random() ** (1 / w), l["id"], dau, w))
    tong = sum(x[3] for x in ds)
    ds.sort(key=lambda x: -x[0])
    return [(i, dau, round(min(1, ngan_sach * w / tong), 4)) for _, i, dau, w in ds[:ngan_sach]]


def uoc_luong(chon, diem):
    return round(sum(diem[i] / p for i, _, p in chon) / sum(1 / p for _, _, p in chon), 3)
