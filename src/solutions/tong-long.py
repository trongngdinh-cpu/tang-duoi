def tong(ds):
    s = 0
    for x in ds:
        if isinstance(x, list):
            s += tong(x)
        else:
            s += x
    return s
