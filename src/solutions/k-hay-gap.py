def k_hay_gap(ds, k):
    dem = {}
    for x in ds:
        dem[x] = dem.get(x, 0) + 1
    return sorted(dem, key=lambda x: (-dem[x], x))[:k]
