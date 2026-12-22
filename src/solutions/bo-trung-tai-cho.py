def bo_trung(ds):
    ghi = 0
    for x in ds:
        if ghi == 0 or x != ds[ghi - 1]:
            ds[ghi] = x
            ghi += 1
    return ghi
