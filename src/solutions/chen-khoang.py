def chen(ds, moi):
    trai = [k for k in ds if k[1] < moi[0]]
    phai = [k for k in ds if k[0] > moi[1]]
    cham = ds[len(trai):len(ds) - len(phai)]
    if cham:
        moi = [min(moi[0], cham[0][0]), max(moi[1], cham[-1][1])]
    return trai + [moi] + phai
