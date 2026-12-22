def chia_duoc(ds):
    tong = sum(ds)
    if tong % 2:
        return False
    dat = {0}
    for x in ds:
        dat |= {t + x for t in dat if t + x <= tong // 2}
    return tong // 2 in dat
