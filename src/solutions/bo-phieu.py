from collections import Counter

def phieu(tra_loi, nguong=0.5):
    c = Counter(t.strip().lower().removesuffix(".") for t in tra_loi if t is not None)
    if not c:
        return None, 0.0
    dap, n = c.most_common(1)[0]
    ti_le = n / len(tra_loi)
    return dap if ti_le >= nguong else None, round(ti_le, 2)
