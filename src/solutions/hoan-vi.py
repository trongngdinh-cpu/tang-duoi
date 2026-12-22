def hoan_vi(ds):
    ra, dang, dung = [], [], [False] * len(ds)

    def thu():
        if len(dang) == len(ds):
            ra.append(dang[:])
            return
        for i, x in enumerate(ds):
            if dung[i]:
                continue
            dung[i] = True
            dang.append(x)
            thu()
            dang.pop()
            dung[i] = False

    thu()
    return ra
