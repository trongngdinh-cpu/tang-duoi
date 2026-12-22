def ve_re(n, chuyen, dau, dich, k):
    gia = [float("inf")] * n
    gia[dau] = 0
    for _ in range(k + 1):
        moi = gia[:]
        for u, v, w in chuyen:
            moi[v] = min(moi[v], gia[u] + w)
        gia = moi
    return gia[dich] if gia[dich] < float("inf") else -1
