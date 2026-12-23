import math

class GioiHan:
    def __init__(self, redis, toi_da, giay):
        self.redis, self.toi_da, self.giay = redis, toi_da, giay

    def cho(self, khach, luc):
        g, m = self.giay, self.toi_da
        o = int(luc // g)
        qua = luc / g - o
        try:
            nay = self.redis.cong(f"{khach}:{o}", 2 * g)  #: Đếm ở Redis nên mọi máy chủ dùng chung một con số.
            truoc = self.redis.lay(f"{khach}:{o - 1}")
        except Exception:
            return True, 0, 0  #: Redis chết thì cho qua. Bộ giới hạn hỏng không được kéo cả dịch vụ chết theo.
        uoc = truoc * (1 - qua) + nay  #: Cửa sổ trước chỉ tính phần còn nằm trong khoảng vừa qua. Nhờ vậy không ai dồn gấp đôi ở ranh giới hai phút.
        if uoc <= m:
            return True, max(0, int(m - uoc)), 0
        cho = None
        if nay + 1 <= m:
            x = 1 - (m - nay - 1) / truoc
            if x <= 1:
                cho = (x - qua) * g
        if cho is None:
            y = max(0, 1 - (m - 1) / nay)
            cho = (1 - qua + y) * g
        return False, 0, max(1, math.ceil(cho - 1e-9))
