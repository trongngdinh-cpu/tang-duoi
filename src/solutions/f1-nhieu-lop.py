def f1(that, doan):
    rieng, dung = {}, 0
    for c in sorted({*that, *doan}):
        tp = sum(t == d == c for t, d in zip(that, doan))
        dung += tp
        rieng[c] = 2 * tp / (that.count(c) + doan.count(c))
    return rieng, sum(rieng.values()) / len(rieng), dung / len(that)
