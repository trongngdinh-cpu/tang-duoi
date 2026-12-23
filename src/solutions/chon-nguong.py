def nguong(diem, dung):
    can, tot = sum(map(bool, dung)), (None, 0.0)
    if not can:
        return tot
    for t in sorted(set(diem), reverse=True):
        doan = [d for s, d in zip(diem, dung) if s >= t]
        f1 = 2 * sum(map(bool, doan)) / (len(doan) + can)
        if f1 > tot[1]:
            tot = (t, f1)
    return tot[0], round(tot[1], 3)
