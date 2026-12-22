def gop(ds):
    ra = []
    for dau, cuoi in sorted(ds):
        if ra and dau <= ra[-1][1]:
            ra[-1][1] = max(ra[-1][1], cuoi)
        else:
            ra.append([dau, cuoi])
    return ra
