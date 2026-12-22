def bo_nho(tham_so, byte, che_do, kich_hoat=0):
    n = tham_so * byte
    if che_do != "chay":
        n = 2 * n + kich_hoat
    if che_do == "adam":
        n += 8 * tham_so + (4 * tham_so if byte < 4 else 0)
    return round(n / 1e9, 2)
