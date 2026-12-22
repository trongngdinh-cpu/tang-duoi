def lon_nhat(ds):
    if not ds:
        return None
    vi_tri = 0
    for i, x in enumerate(ds):
        if x > ds[vi_tri]:
            vi_tri = i
    return ds[vi_tri], vi_tri
