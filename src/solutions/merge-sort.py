def sap(ds):
    if len(ds) < 2:
        return ds[:]
    giua = len(ds) // 2
    a, b = sap(ds[:giua]), sap(ds[giua:])
    ra, i, j = [], 0, 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            ra.append(a[i])
            i += 1
        else:
            ra.append(b[j])
            j += 1
    return ra + a[i:] + b[j:]
