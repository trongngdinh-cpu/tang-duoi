import math

def can_bao_nhieu(p, lech):
    return max(1, math.ceil(1.96 ** 2 * p * (1 - p) / lech ** 2 - 1e-9))  #: Lật ngược công thức khoảng tin cậy để tìm n. Muốn sai số nhỏ đi một nửa thì cần gấp **bốn** lần câu test.
