def cho_cat(x, y):
    ds = sorted(zip(x, y))
    n, tong, a, tot = len(ds), sum(y), 0, None
    lan = lambda so, mot: 2 * mot * (so - mot) / so
    for k in range(1, n):
        a += ds[k - 1][1]
        if ds[k][0] == ds[k - 1][0]:
            continue
        g = (lan(k, a) + lan(n - k, tong - a)) / n
        if tot is None or g < tot[1] - 1e-15:
            tot = ((ds[k][0] + ds[k - 1][0]) / 2, g)
    return tot
