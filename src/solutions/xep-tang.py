def xep(cau, nho, lon, chac, nguong):
    ra, tong, len_lon = [], 0, 0
    for c in cau:
        try:
            t, tien = nho(c)
            tong += tien
            du = chac(c, t) >= nguong
        except Exception:
            du = False
        if not du:
            t, tien = lon(c)
            tong += tien
            len_lon += 1
        ra.append(t)
    return ra, round(tong, 6), round(len_lon / max(len(cau), 1), 3)
