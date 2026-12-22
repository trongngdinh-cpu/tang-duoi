def xoay(ds, k):
    if not ds:
        return
    k %= len(ds)
    ds[:] = ds[len(ds) - k:] + ds[:len(ds) - k]
