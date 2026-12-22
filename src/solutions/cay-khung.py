def noi_re(n, canh):
    cha = list(range(n))

    def tim(x):
        while cha[x] != x:
            cha[x] = cha[cha[x]]
            x = cha[x]
        return x

    tong, con = 0, n - 1
    for a, b, gia in sorted(canh, key=lambda c: c[2]):
        x, y = tim(a), tim(b)
        if x != y:
            cha[x] = y
            tong, con = tong + gia, con - 1
    return tong if con == 0 else -1
