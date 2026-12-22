def luy_thua(a, n):
    if n == 0:
        return 1
    nua = luy_thua(a, n // 2)
    if n % 2 == 0:
        return nua * nua
    return nua * nua * a
