def cac_luot(n, luot, cho=0):
    d = n // (luot + 1)
    ra = []
    for i in range(luot):
        dau = n - (luot - i) * d
        ra.append((range(0, max(0, dau - cho)), range(dau, dau + d)))
    return ra
