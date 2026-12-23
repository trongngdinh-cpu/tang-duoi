def nguong(tu_tin, dung, thuong=1.0, phat=4.0):
    ds = sorted(zip(tu_tin, dung), key=lambda x: -x[0])
    tot, diem, so_dung = (float("inf"), 0, 0.0, 0.0), 0, 0
    for i, (t, d) in enumerate(ds, 1):
        diem += thuong if d else -phat
        so_dung += bool(d)
        if (i == len(ds) or ds[i][0] != t) and diem > tot[1]:
            tot = (t, diem, round(i / len(ds), 3), round(so_dung / i, 3))
    return tot
