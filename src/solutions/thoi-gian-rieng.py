from collections import defaultdict

def rieng(span):
    con, ra = defaultdict(list), defaultdict(float)
    for s in span:
        con[s["cha"]].append((s["dau"], s["cuoi"]))
    for s in span:
        phu, het = 0, s["dau"]
        for a, b in sorted(con[s["id"]]):
            a, b = max(a, het), min(b, s["cuoi"])
            if b > a:
                phu, het = phu + b - a, b
        ra[s["ten"]] += s["cuoi"] - s["dau"] - phu
    return {t: round(v, 6) for t, v in ra.items()}
