def canh_thua(canh):
    cha = list(range(max((max(c) for c in canh), default=0) + 1))

    def tim(x):
        while cha[x] != x:
            cha[x] = cha[cha[x]]
            x = cha[x]
        return x

    for a, b in canh:
        x, y = tim(a), tim(b)
        if x == y:
            return [a, b]
        cha[y] = x
    return None
