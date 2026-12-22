from bisect import bisect_left

def dai_nhat(ds):
    cuoi = []
    for x in ds:
        i = bisect_left(cuoi, x)
        if i == len(cuoi):
            cuoi.append(x)
        else:
            cuoi[i] = x
    return len(cuoi)
