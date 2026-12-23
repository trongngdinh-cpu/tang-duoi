from collections import deque

LUAT = ((3600, 300, 14.4, "gọi ngay"), (21600, 1800, 6, "gọi ngay"), (259200, 21600, 1, "sáng mai"))

class CanhBao:
    def __init__(self, muc_tieu=0.99, luat=LUAT):
        self.cho_hong, self.luat, self.ds = 1 - muc_tieu, luat, deque()
        self.dai = max(l[0] for l in luat)

    def ghi(self, luc, tong, hong):
        self.ds.append((luc, tong, hong))
        while self.ds[0][0] <= luc - self.dai:
            self.ds.popleft()

    def _dot(self, luc, w):
        trong = [(t, h) for l, t, h in self.ds if luc - w < l <= luc]
        tong = sum(t for t, _ in trong)
        return (sum(h for _, h in trong) / tong / self.cho_hong if tong else 0.0), tong  #: Đang hỏng nhanh gấp mấy lần mức cho phép.

    def xem(self, luc):
        for dai, ngan, nguong, muc in self.luat:
            d, n = self._dot(luc, dai)
            if n >= 100 and d >= nguong - 1e-9 and self._dot(luc, ngan)[0] >= nguong - 1e-9:  #: Phải đỏ ở **cả hai** cửa sổ. Cửa sổ dài để khỏi báo vì một cú nhảy ngắn, cửa sổ ngắn để biết sự cố còn đang diễn ra.
                return muc, round(d, 2)
        return None

    def con_lai(self, luc):
        return round(1 - self._dot(luc, self.dai)[0], 3)  #: Còn lại bao nhiêu phần được phép hỏng.
