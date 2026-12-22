def ranh_chung(lich, tu, toi, phut):
    luc = tu
    for a, b in sorted(k for ds in lich for k in ds):
        if min(a, toi) - luc >= phut:
            break
        luc = max(luc, b)
    return [luc, luc + phut] if luc + phut <= toi else None
