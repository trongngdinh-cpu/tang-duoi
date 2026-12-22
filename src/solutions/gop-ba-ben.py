def gop3(goc, a, b):
    KHONG = object()
    ra, xung_dot = {}, []
    for k in sorted(goc.keys() | a.keys() | b.keys()):
        g, x, y = (d.get(k, KHONG) for d in (goc, a, b))
        if x == y or y == g:
            v = x
        elif x == g:
            v = y
        else:
            v = g
            xung_dot.append(k)
        if v is not KHONG:
            ra[k] = v
    return ra, xung_dot
