def f1(that, du_doan):
    rieng, dung = {}, 0
    for c in sorted({*that, *du_doan}):
        tp = sum(t == d == c for t, d in zip(that, du_doan))
        dung += tp
        rieng[c] = 2 * tp / (that.count(c) + du_doan.count(c))
    return rieng, sum(rieng.values()) / len(rieng), dung / len(that)
