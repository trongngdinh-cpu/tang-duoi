def dem_tu(cau):
    dem = {}
    for tu in cau.lower().split():
        dem[tu] = dem.get(tu, 0) + 1
    return dem
