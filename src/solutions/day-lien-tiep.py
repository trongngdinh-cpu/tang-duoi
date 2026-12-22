def dai_nhat(ds):
    co, tot = set(ds), 0
    for x in co:
        if x - 1 not in co:
            k = 1
            while x + k in co:
                k += 1
            tot = max(tot, k)
    return tot
