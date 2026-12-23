def me(viec, toi_da, cho):
    ra, mo, ds = [], None, []
    for t, v in viec:
        if ds and t > mo + cho:
            ra.append((mo + cho, ds))
            ds = []
        if not ds:
            mo = t
        ds.append(v)
        if len(ds) == toi_da:
            ra.append((t, ds))
            ds = []
    if ds:
        ra.append((mo + cho, ds))
    return ra
