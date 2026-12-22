def xep_mau(ds):
    dau, i, cuoi = 0, 0, len(ds) - 1
    while i <= cuoi:
        if ds[i] == 0:
            ds[dau], ds[i] = ds[i], ds[dau]
            dau, i = dau + 1, i + 1
        elif ds[i] == 2:
            ds[cuoi], ds[i] = ds[i], ds[cuoi]
            cuoi -= 1
        else:
            i += 1
    return ds
