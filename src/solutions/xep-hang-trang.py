def pagerank(lien_ket, d=0.85):
    n = len(lien_ket)
    diem = [1 / n] * n
    while True:
        cut = sum(x for x, ds in zip(diem, lien_ket) if not ds)
        moi = [(1 - d) / n + d * cut / n] * n
        for x, ds in zip(diem, lien_ket):
            for j in ds:
                moi[j] += d * x / len(ds)
        lech = sum(abs(a - b) for a, b in zip(moi, diem))
        diem = moi
        if lech < 1e-10:
            return diem
