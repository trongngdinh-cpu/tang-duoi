import asyncio
import heapq

class DongHo:
    def __init__(self, luc=0):
        self.luc, self.lich, self.stt = luc, [], 0

    def __call__(self):
        return self.luc

    def hen(self, giay, f):
        heapq.heappush(self.lich, (self.luc + giay, self.stt, f))  #: `stt` để hai việc hẹn cùng lúc thì việc hẹn trước chạy trước.
        self.stt += 1

    def tien(self, giay):
        if giay < 0:
            raise ValueError("thời gian không quay ngược")
        dich = self.luc + giay
        while self.lich and self.lich[0][0] <= dich:
            self.luc, _, f = heapq.heappop(self.lich)  #: Đồng hồ nhảy thẳng tới giờ của từng việc, nên test chờ 1 tiếng mà chạy xong ngay.
            f()
        self.luc = dich

    async def ngu(self, giay):
        self.tien(giay)
        await asyncio.sleep(0)  #: Nhường cho các việc khác chạy một nhịp.
