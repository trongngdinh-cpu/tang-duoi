from math import comb

def so_sanh(that, a, b):
    kq = [(t == x, t == y) for t, x, y in zip(that, a, b, strict=True)]
    m = len(kq)
    chi_a, chi_b = kq.count((True, False)), kq.count((False, True))
    n = chi_a + chi_b
    p = min(1.0, 2 * sum(comb(n, i) for i in range(min(chi_a, chi_b) + 1)) / 2 ** n)
    return {"a": sum(x for x, _ in kq) / m, "b": sum(y for _, y in kq) / m, "chi_a": chi_a, "chi_b": chi_b, "p": p}
