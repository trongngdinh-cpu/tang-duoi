def chen(ds):
    for i in range(1, len(ds)):
        x, j = ds[i], i
        while j > 0 and ds[j - 1] > x:
            ds[j] = ds[j - 1]
            j -= 1
        ds[j] = x
    return ds
