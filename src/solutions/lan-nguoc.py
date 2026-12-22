import math

def lan_nguoc(nut, gia_tri):
    gt = dict(gia_tri)
    for ten, phep, vao in nut:
        a, b = gt[vao[0]], gt[vao[-1]]
        gt[ten] = {"+": lambda: a + b, "-": lambda: a - b, "*": lambda: a * b,
                   "exp": lambda: math.exp(a), "relu": lambda: max(0, a)}[phep]()
    d = dict.fromkeys(gt, 0)
    cuoi = nut[-1][0]
    d[cuoi] = 1
    for ten, phep, vao in reversed(nut):
        a, b, g = vao[0], vao[-1], d[ten]
        if phep in "+-":
            d[a] += g
            d[b] += g if phep == "+" else -g
        elif phep == "*":
            d[a] += g * gt[b]
            d[b] += g * gt[a]
        elif phep == "exp":
            d[a] += g * gt[ten]
        else:
            d[a] += g if gt[a] > 0 else 0
    return gt[cuoi], {k: d[k] for k in gia_tri}
