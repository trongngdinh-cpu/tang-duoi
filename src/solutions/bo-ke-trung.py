def bo_trung(ds):
    ra = []
    for x in ds:
        if not ra or x != ra[-1]:
            ra.append(x)
    return ra
