import asyncio
import heapq

class DongHo:
    def __init__(self, luc=0):
        self.luc, self.lich, self.stt = luc, [], 0

    def __call__(self):
        return self.luc

    def hen(self, giay, f):
        heapq.heappush(self.lich, (self.luc + giay, self.stt, f))
        self.stt += 1

    def tien(self, giay):
        if giay < 0:
            raise ValueError("thời gian không quay ngược")
        dich = self.luc + giay
        while self.lich and self.lich[0][0] <= dich:
            self.luc, _, f = heapq.heappop(self.lich)
            f()
        self.luc = dich

    async def ngu(self, giay):
        self.tien(giay)
        await asyncio.sleep(0)
