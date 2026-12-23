def re(chay, it_nhat=2):
    cay = {}
    for d, dung in chay:
        for i in range(len(d) + 1):
            o = cay.setdefault(tuple(d[:i]), {}).setdefault(d[i] if i < len(d) else "<hết>", [0, 0])
            o[0] += bool(dung)
            o[1] += 1
    uv = []
    for sau, nhanh in cay.items():
        if sum(n >= it_nhat for _, n in nhanh.values()) < 2:
            continue
        c, n = sum(x for x, _ in nhanh.values()), sum(x for _, x in nhanh.values())
        for buoc, (a, b) in nhanh.items():
            if b >= it_nhat:
                chenh = (c - a) / (n - b) - a / b
                if chenh > 1e-12:
                    uv.append(((-round(chenh, 9), -b, len(sau), sau, buoc), (a, b), (c - a, n - b), chenh))
    if not uv:
        return None
    k, dung, khac, chenh = min(uv)
    return {"sau": k[3], "buoc": k[4], "dung": dung, "khac": khac, "chenh": round(chenh, 3)}
