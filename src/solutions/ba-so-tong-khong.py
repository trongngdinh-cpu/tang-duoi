def ba_so(ds):
    ds, ra = sorted(ds), []
    for i, a in enumerate(ds):
        if i and a == ds[i - 1]:
            continue
        t, p = i + 1, len(ds) - 1
        while t < p:
            s = a + ds[t] + ds[p]
            if s < 0:
                t += 1
            elif s > 0:
                p -= 1
            else:
                ra.append([a, ds[t], ds[p]])
                t += 1
                while t < p and ds[t] == ds[t - 1]:
                    t += 1
    return ra
