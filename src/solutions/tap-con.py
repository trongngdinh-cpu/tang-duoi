def tap_con(ds):
    ra, dang = [], []

    def thu(i):
        if i == len(ds):
            ra.append(dang[:])
            return
        dang.append(ds[i])
        thu(i + 1)
        dang.pop()
        thu(i + 1)

    thu(0)
    return ra
