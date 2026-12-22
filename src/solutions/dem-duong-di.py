from math import comb

def duong_di(L, g):
    phan = [comb(L, k) * g ** k for k in range(L + 1)]
    return 2 ** L, L / 2, round(sum(phan[:L // 2 + 1]) / sum(phan), 4)
