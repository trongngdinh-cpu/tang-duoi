from math import comb

def mcnemar(cu, moi):
    b = sum(1 for x, y in zip(cu, moi) if x and not y)
    c = sum(1 for x, y in zip(cu, moi) if y and not x)
    n = b + c
    tu = 2 * sum(comb(n, k) for k in range(min(b, c) + 1))
    return b, c, 1.0 if tu >= 2 ** n else round(tu / 2 ** n, 4)
