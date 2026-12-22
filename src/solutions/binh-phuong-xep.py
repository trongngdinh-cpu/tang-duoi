def binh_phuong(ds):
    ra = [0] * len(ds)
    trai, phai = 0, len(ds) - 1
    for i in range(len(ds) - 1, -1, -1):
        if abs(ds[trai]) > abs(ds[phai]):
            ra[i] = ds[trai] ** 2
            trai += 1
        else:
            ra[i] = ds[phai] ** 2
            phai -= 1
    return ra
