import math
from bisect import bisect_right
from collections import Counter

def psi(goc, nay, ngan=10):
    if not goc or not nay:
        raise ValueError("cần dữ liệu ở cả hai bên")
    if isinstance(goc[0], (int, float)) and not isinstance(goc[0], bool):
        s = sorted(goc)
        moc = sorted({s[len(s) * i // ngan] for i in range(1, ngan)})
        o = range(len(moc) + 1)
        ten = ["mọi giá trị"] if not moc else [f"dưới {moc[0]}", *(f"[{a}, {b})" for a, b in zip(moc, moc[1:])), f"từ {moc[-1]}"]
        g, m = (Counter(bisect_right(moc, x) for x in ds) for ds in (goc, nay))
    else:
        o = ten = sorted({*goc, *nay}, key=str)
        g, m = Counter(goc), Counter(nay)
    k, gop = len(o), []
    for i in o:
        e, a = (g[i] + 0.5) / (len(goc) + 0.5 * k), (m[i] + 0.5) / (len(nay) + 0.5 * k)
        gop.append((a - e) * math.log(a / e))
    j, tong = gop.index(max(gop)), sum(gop)
    return {"psi": round(tong, 4), "muc": "yên" if tong < 0.1 else "nên xem" if tong < 0.25 else "đã đổi",
            "do": ten[j], "tu": (round(g[o[j]] / len(goc), 3), round(m[o[j]] / len(nay), 3))}
