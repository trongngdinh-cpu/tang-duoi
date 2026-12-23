def xac_suat(dem, truoc, V, d=0.75):
    p = [1 / V] * V
    for m in range(min(len(dem), len(truoc) + 1)):
        c = dem[m].get(tuple(truoc[len(truoc) - m:]))
        if c:
            tong = sum(c.values())
            du = d * len(c) / tong
            p = [max(c.get(w, 0) - d, 0) / tong + du * p[w] for w in range(V)]
    return p
