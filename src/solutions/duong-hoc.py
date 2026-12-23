import math

def nen_mua(n, train, val, muc_tieu):
    u = [1 / math.sqrt(k) for k in n]  #: Sai số thường giảm theo 1/√n, nên vẽ theo trục này thì ra gần như đường thẳng.
    mu, mv = sum(u) / len(u), sum(val) / len(val)
    b = sum((x - mu) * (y - mv) for x, y in zip(u, val)) / sum((x - mu) ** 2 for x in u)
    a = mv - b * mu  #: Kéo đường thẳng tới chỗ dữ liệu vô hạn: sai số thấp nhất có thể đạt được.
    if a >= muc_tieu or b <= 1e-12:  #: Sàn vẫn cao hơn mục tiêu thì mua thêm dữ liệu cũng vô ích, phải đổi mô hình hoặc đặc trưng.
        return a, None
    return a, math.ceil((b / (muc_tieu - a)) ** 2 - 1e-6)
