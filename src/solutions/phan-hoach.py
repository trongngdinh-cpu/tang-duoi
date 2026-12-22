def chia(ds, lo, hi):
    moc, ghi = ds[hi], lo
    for doc in range(lo, hi):
        if ds[doc] < moc:
            ds[ghi], ds[doc] = ds[doc], ds[ghi]
            ghi += 1
    ds[ghi], ds[hi] = ds[hi], ds[ghi]
    return ghi
