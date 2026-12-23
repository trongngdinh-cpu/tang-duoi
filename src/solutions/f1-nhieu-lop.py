def f1(that, du_doan):
    rieng, dung = {}, 0
    for c in sorted({*that, *du_doan}):
        tp = sum(t == d == c for t, d in zip(that, du_doan))  #: Đúng khi cả thật và đoán cùng là lớp `c`.
        dung += tp
        rieng[c] = 2 * tp / (that.count(c) + du_doan.count(c))
    return rieng, sum(rieng.values()) / len(rieng), dung / len(that)  #: Macro coi mọi lớp như nhau, nên lớp hiếm mà kém thì kéo điểm xuống. Con số cuối cùng chính là accuracy.
