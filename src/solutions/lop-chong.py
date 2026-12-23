def nhin(lop):
    thay, tung, nang = {}, set(), 0
    for l in lop:
        for p, c in l.items():
            if c is None:
                for q in [q for q in thay if q == p or (p.endswith("/") and q.startswith(p))]:
                    del thay[q]
        for p, c in l.items():
            if c is not None:
                thay[p] = c
                tung.add(p)
                nang += len(c)
    return {"thay": thay, "nang": nang, "thua": nang - sum(map(len, thay.values())), "con_lo": sorted(tung - thay.keys())}
