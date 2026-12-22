def nhieu_nhat(ds):
    truoc, nay = 0, 0
    for x in ds:
        truoc, nay = nay, max(nay, truoc + x)
    return nay
