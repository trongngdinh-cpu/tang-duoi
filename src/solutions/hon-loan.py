from itertools import combinations

def tim(loi, chay, toi_da=3, song=None):
    n = 0

    def giu(s):
        nonlocal n
        n += 1
        try:
            return bool(chay(frozenset(s)))
        except Exception:
            return False

    if not giu(()):
        raise ValueError("hệ thống đang hỏng sẵn")
    hong = []
    for co in range(1, toi_da + 1):
        for t in combinations(loi, co):
            if not any(set(h) <= set(t) for h in hong) and not giu(t):
                hong.append(t)
    if song is None:
        return hong, n, None

    def p(ds, con):
        if any(not h for h in ds):
            return 1.0
        if not ds:
            return 0.0
        x, *con = con
        return song[x] * p([h - {x} for h in ds], con) + (1 - song[x]) * p([h for h in ds if x not in h], con)

    dung = [x for x in loi if any(x in h for h in hong)]
    return hong, n, round(p([frozenset(h) for h in hong], dung), 6)
