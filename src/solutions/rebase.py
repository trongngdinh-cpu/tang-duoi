def rebase(cha, thay_doi, goc_file, nhanh, dich):
    def duong(c):
        ra = []
        while c is not None:
            ra.append(c)
            c = cha[c]
        return ra[::-1]

    tren_dich = duong(dich)
    file = dict(goc_file)
    for c in tren_dich:
        file.update(thay_doi[c])
    moi = []
    for c in duong(nhanh):
        if c in tren_dich:
            continue
        sau = {**file, **thay_doi[c]}
        if sau != file:
            moi.append(c + "'")
            file = sau
    return moi, file
