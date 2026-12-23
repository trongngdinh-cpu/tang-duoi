from math import comb

def mcnemar(cu, moi):
    b = sum(1 for x, y in zip(cu, moi) if x and not y)  #: Chỉ đếm những câu mà hai bản cho kết quả **khác nhau**.
    c = sum(1 for x, y in zip(cu, moi) if y and not x)
    n = b + c
    tu = 2 * sum(comb(n, k) for k in range(min(b, c) + 1))  #: Hai bản ngang nhau thì các câu này chia đôi như tung đồng xu. Tính xác suất lệch cỡ này hoặc hơn.
    return b, c, 1.0 if tu >= 2 ** n else round(tu / 2 ** n, 4)
