import asyncio
from contextlib import asynccontextmanager

class Ho:
    def __init__(self, mo, toi_da, cho=5.0):
        self.mo, self.cho, self.sem = mo, cho, asyncio.Semaphore(toi_da)  #: Semaphore giới hạn số kết nối được mượn cùng lúc.
        self.ranh, self.co, self.dang_cho = [], 0, 0

    @asynccontextmanager
    async def muon(self):
        self.dang_cho += 1
        try:
            await asyncio.wait_for(self.sem.acquire(), self.cho)  #: Chờ tới lượt, nhưng không chờ mãi. Quá hạn thì báo lỗi rõ ràng.
        finally:
            self.dang_cho -= 1
        try:
            if self.ranh:  #: Có kết nối rảnh thì lấy dùng lại.
                c = self.ranh.pop()
            else:
                self.co += 1  #: Tăng số đếm **trước** khi mở, vì `await` có thể nhường cho người khác chen vào.
                try:
                    c = await self.mo()
                except BaseException:
                    self.co -= 1  #: Mở hỏng thì trả lại số đếm.
                    raise
            try:
                yield c  #: Đưa kết nối cho người dùng.
            finally:
                if c.hong:  #: Kết nối hỏng thì vứt đi, đừng trả vào hồ cho người sau.
                    c.dong()
                    self.co -= 1
                else:
                    self.ranh.append(c)
        finally:
            self.sem.release()  #: Luôn trả lượt, dù có lỗi hay không.

    def so_lieu(self):
        return {"mo": self.co, "ranh": len(self.ranh), "cho": self.dang_cho}

    async def dong(self):
        while self.ranh:
            self.ranh.pop().dong()
            self.co -= 1
