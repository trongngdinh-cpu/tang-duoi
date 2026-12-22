def do_dai(v):
    return sum(x * x for x in v) ** 0.5

def phan_tich(a, b):
    n = do_dai(a)
    return n, do_dai([x - y for x, y in zip(a, b)]), [x / n if n else 0.0 for x in a]
