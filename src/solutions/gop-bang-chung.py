def gop(y, giong=0.8):
    def ba(s):
        t = s.lower().split()
        return {tuple(t[i:i + 3]) for i in range(len(t) - 2)} or {tuple(t)}

    def so_nhom(ds):
        cha = list(range(len(ds)))

        def goc(x):
            while cha[x] != x:
                x = cha[x]
            return x

        b = [ba(d["trich"]) for d in ds]
        for i in range(len(ds)):
            for j in range(i):
                if ds[i]["mien"] == ds[j]["mien"] or len(b[i] & b[j]) / len(b[i] | b[j]) >= giong:
                    cha[goc(i)] = goc(j)
        return sum(cha[i] == i for i in range(len(ds)))

    nhom = {}
    for d in y:
        nhom.setdefault(d["chu_de"], {}).setdefault(d["gia_tri"], []).append(d)
    ra = {}
    for cd, gt in nhom.items():
        bc = {g: so_nhom(ds) for g, ds in gt.items()}
        nhat, nhi = (sorted(bc.values(), reverse=True) + [0])[:2]
        chon = max(bc, key=bc.get) if nhat > nhi else None
        ra[cd] = {"chon": chon, "bang_chung": bc, "tin": "mau thuan" if chon is None else "chac" if nhat >= 2 and nhat >= 2 * nhi else "yeu"}
    return ra
