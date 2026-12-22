def dem_mon(ds):
    ma = []
    for x in ds:
        ma.append(id(x))
    return len(set(ma))
