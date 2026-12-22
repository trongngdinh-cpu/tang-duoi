def don(ds):
    ghi = 0
    for i in range(len(ds)):
        if ds[i] != 0:
            ds[ghi], ds[i] = ds[i], ds[ghi]
            ghi += 1
    return ds
