def gom(nguon, k):
    lo = []
    for x in nguon:
        lo.append(x)
        if len(lo) == k:
            yield lo
            lo = []
    if lo:
        yield lo
