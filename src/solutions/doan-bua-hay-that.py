from math import comb

def doan_bua(n, dung, p=0.5):
    return sum(comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(dung, n + 1))
