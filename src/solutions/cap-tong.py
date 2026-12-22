def dem_cap(ds, k):
    da_gap, dem = {}, 0
    for x in ds:
        dem += da_gap.get(k - x, 0)
        da_gap[x] = da_gap.get(x, 0) + 1
    return dem
