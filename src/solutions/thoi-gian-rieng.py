from collections import defaultdict

def rieng(span):
    con, ra = defaultdict(list), defaultdict(float)
    for s in span:
        con[s["cha"]].append((s["dau"], s["cuoi"]))
    for s in span:
        phu, het = 0, s["dau"]
        for a, b in sorted(con[s["id"]]):
            a, b = max(a, het), min(b, s["cuoi"])  #: Các việc con có thể chồng lên nhau, chỉ tính phần chưa được tính.
            if b > a:
                phu, het = phu + b - a, b
        ra[s["ten"]] += s["cuoi"] - s["dau"] - phu  #: Thời gian của chính nó là tổng trừ đi phần con chiếm. Con số này cho biết nên tối ưu ở đâu.
    return {t: round(v, 6) for t, v in ra.items()}
