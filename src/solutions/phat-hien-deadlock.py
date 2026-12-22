def ket(giu, cho):
    ra = []
    for dau in cho:
        x = dau
        for _ in range(len(cho)):
            x = giu.get(cho.get(x))
            if x is None or x == dau:
                break
        if x == dau:
            ra.append(dau)
    return sorted(ra)
