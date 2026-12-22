def xoay(ds, k):
    def dao(i, j):
        while i < j:
            ds[i], ds[j] = ds[j], ds[i]
            i, j = i + 1, j - 1

    n = len(ds)
    if n:
        k %= n
        dao(0, n - 1)
        dao(0, k - 1)
        dao(k, n - 1)
    return ds
