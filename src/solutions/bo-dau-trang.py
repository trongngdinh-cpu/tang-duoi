import re

def lam_sach(trang, mep=2, nguong=0.6):
    trang = [[d.strip() for d in t if d.strip()] for t in trang]
    dang = lambda d: re.sub(r"\d+", "#", d).lower()
    o_mep = lambda i, n: i < mep or i >= n - mep
    dem = {}
    for t in trang:
        for d in {dang(d) for i, d in enumerate(t) if o_mep(i, len(t))}:
            dem[d] = dem.get(d, 0) + 1
    khung = {d for d, n in dem.items() if len(trang) >= 3 and n >= nguong * len(trang)}
    muc = re.compile(r"(điều|chương|mục|phần)\s+\w+|\d+[.)]|[a-zđ]\)|[-•*]\s", re.I)
    ra = []
    for so, t in enumerate(trang, 1):
        for i, d in enumerate(t):
            if o_mep(i, len(t)) and dang(d) in khung:
                continue
            if ra and ra[-1][0][-1] not in ".:!?;" and not muc.match(d):
                cu, tr = ra[-1]
                if re.search(r"[^\W\d_]-$", cu) and d[0].islower():
                    ra[-1] = cu[:-1] + d, tr
                else:
                    ra[-1] = f"{cu} {d}", tr
            else:
                ra.append((d, so))
    return ra
