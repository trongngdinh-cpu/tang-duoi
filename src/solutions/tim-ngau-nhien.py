import math
import random

def tim(cham, khong_gian, lan, hat=0):
    r = random.Random(hat)

    def boc(k):
        if isinstance(k, list):
            return r.choice(k)
        thap, cao, kieu = k
        return math.exp(r.uniform(math.log(thap), math.log(cao))) if kieu == "log" else r.uniform(thap, cao)  #: Learning rate nên bốc trên thang log: từ 0.0001 tới 0.001 cũng quan trọng như từ 0.01 tới 0.1.

    tot = (None, -math.inf)
    for _ in range(lan):
        c = {ten: boc(k) for ten, k in khong_gian.items()}
        try:
            d = cham(c)
        except Exception:  #: Một cấu hình làm chương trình lỗi thì tính là kém nhất, không để hỏng cả đêm tìm kiếm.
            d = -math.inf
        if tot[0] is None or d > tot[1]:
            tot = (c, d)
    return tot
