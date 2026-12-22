def chu_dau(s):
    dem = {}
    for c in s:
        dem[c] = dem.get(c, 0) + 1
    for i, c in enumerate(s):
        if dem[c] == 1:
            return i
    return -1
