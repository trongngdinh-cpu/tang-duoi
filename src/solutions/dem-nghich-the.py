def nghich_the(ds):
    def sap(a):
        if len(a) < 2:
            return a, 0
        g = len(a) // 2
        (t, x), (p, y) = sap(a[:g]), sap(a[g:])
        ra, i, j, dem = [], 0, 0, x + y
        while i < len(t) and j < len(p):
            if t[i] <= p[j]:
                ra.append(t[i])
                i += 1
            else:
                ra.append(p[j])
                j += 1
                dem += len(t) - i
        return ra + t[i:] + p[j:], dem

    return sap(ds)[1]
