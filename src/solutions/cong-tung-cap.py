def giam(a, phep):
    nhip = 0
    while len(a) > 1:
        a = [phep(a[i], a[i + 1]) if i + 1 < len(a) else a[i] for i in range(0, len(a), 2)]
        nhip += 1
    return a[0], nhip
