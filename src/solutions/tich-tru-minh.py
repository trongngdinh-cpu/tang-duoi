def tich(ds):
    ra, trai = [], 1
    for x in ds:
        ra.append(trai)
        trai *= x
    phai = 1
    for i in range(len(ds) - 1, -1, -1):
        ra[i] *= phai
        phai *= ds[i]
    return ra
