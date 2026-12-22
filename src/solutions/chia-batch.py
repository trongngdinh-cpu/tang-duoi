def chia(ds, k):
    ra = []
    for i in range(0, len(ds), k):
        ra.append(ds[i:i + k])
    return ra
