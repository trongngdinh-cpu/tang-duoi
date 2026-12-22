def chan_le(ds):
    ghi = 0
    for i, x in enumerate(ds):
        if x % 2 == 0:
            ds[ghi], ds[i] = ds[i], ds[ghi]
            ghi += 1
    return ghi
