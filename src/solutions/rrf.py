def rrf(ds, k=60, trong_so=None, top=None):
    trong_so = [1] * len(ds) if trong_so is None else trong_so
    if len(trong_so) != len(ds):
        raise ValueError("số trọng số phải bằng số danh sách")
    diem, tot = {}, {}
    for d, w in zip(ds, trong_so):
        for h, i in enumerate(dict.fromkeys(d), 1):
            diem[i] = diem.get(i, 0) + w / (k + h)
            tot[i] = min(tot.get(i, h), h)
    xep = sorted(diem, key=lambda i: (-round(diem[i], 6), tot[i]))
    return [(i, round(diem[i], 6)) for i in xep[:top]]
