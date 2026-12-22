def tong_chan(ds):
    tong = 0
    for x in ds:
        if x % 2 == 0:
            tong += x
    return tong
