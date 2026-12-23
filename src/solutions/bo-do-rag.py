from collections import Counter

TU_CHOI = "Tài liệu không nói."

def do(mau, tach, ung_ho):
    ti_le = lambda ys, chu: sum(any(ung_ho(c, y) for c in chu) for y in ys) / len(ys) if ys else 1.0
    tb = lambda ds: round(sum(ds) / len(ds), 3) if ds else None
    R, B, D, T, loi = [], [], [], [], Counter()
    for m in mau:
        tu_choi = m["tra_loi"] == TU_CHOI
        if m["dap_an"] is None:
            T.append(tu_choi)
            loi["ok" if tu_choi else "bia"] += 1
            continue
        can = tach(m["dap_an"])
        r = ti_le(can, m["doan"])
        b = None if tu_choi else ti_le(tach(m["tra_loi"]), m["doan"])
        d = 0.0 if tu_choi else ti_le(can, [m["tra_loi"]])
        R.append(r)
        D.append(d)
        if b is not None:
            B.append(b)
        loi["ok" if d >= 0.8 else "tim" if r < 0.8 else "nhat" if tu_choi else "bia" if b < 0.8 else "khac"] += 1
    return {"recall": tb(R), "bam": tb(B), "dung": tb(D), "tu_choi_dung": tb(T), "loi": dict(loi)}
