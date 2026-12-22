def tich_luy(ds):
    ra, tong = [], 0
    for x in ds:
        tong += x
        ra.append(tong)
    return ra
