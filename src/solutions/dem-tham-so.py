def dem(co):
    n = sum(a * b + b for a, b in zip(co, co[1:]))
    return n, 4 * n
