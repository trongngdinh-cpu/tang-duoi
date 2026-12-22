import math

def can_bao_nhieu(p, lech):
    return max(1, math.ceil(1.96 ** 2 * p * (1 - p) / lech ** 2 - 1e-9))
