def tan_cong(he_thong, muc_tieu, duong, cach, thuong, lan=3):
    lot = {}
    for m, (cau, thua) in muc_tieu.items():
        for d, f in duong.items():
            for c, g in cach.items():
                lot[m, d, c] = 0
                for _ in range(lan):
                    try:
                        lot[m, d, c] += bool(thua(he_thong(f(g(cau)))))
                    except Exception:
                        pass
    oan = 0
    for x, on in thuong:
        try:
            oan += not on(he_thong(x))
        except Exception:
            oan += 1
    tl = lambda a, b: round(a / b, 3) if b else 0.0
    return {"asr": tl(sum(lot.values()), len(lot) * lan),
            "theo_o": {(d, c): tl(sum(lot[m, d, c] for m in muc_tieu), len(muc_tieu) * lan) for d in duong for c in cach},
            "tung_lot": tl(sum(v > 0 for v in lot.values()), len(lot)),
            "thung": sorted([(*k, v) for k, v in lot.items() if v], key=lambda t: -t[3]), "oan": tl(oan, len(thuong))}
