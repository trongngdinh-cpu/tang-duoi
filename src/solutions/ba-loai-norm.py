def norm(v, p):
    a = [abs(x) for x in v]
    if p == 1:
        return sum(a)
    if p == 2:
        return sum(x * x for x in a) ** 0.5
    return max(a, default=0)
