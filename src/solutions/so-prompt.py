from math import comb

def so(model, cu, moi, de, cham):
    def dung(tao, x, d):
        try:
            return bool(cham(model(tao(x)), d))
        except Exception:
            return False

    a = [dung(cu, x, d) for x, d in de]
    b = [dung(moi, x, d) for x, d in de]
    sua = [i for i, (c, m) in enumerate(zip(a, b)) if m and not c]
    hong = [i for i, (c, m) in enumerate(zip(a, b)) if c and not m]
    n, k = len(sua) + len(hong), min(len(sua), len(hong))
    p = min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n) if n else 1.0
    return {"cu": round(sum(a) / len(de), 3), "moi": round(sum(b) / len(de), 3), "sua": sua, "hong": hong, "p": round(p, 4)}
