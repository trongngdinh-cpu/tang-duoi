import asyncio
from contextlib import asynccontextmanager

class Ho:
    def __init__(self, mo, toi_da, cho=5.0):
        self.mo, self.cho, self.sem = mo, cho, asyncio.Semaphore(toi_da)
        self.ranh, self.co, self.dang_cho = [], 0, 0

    @asynccontextmanager
    async def muon(self):
        self.dang_cho += 1
        try:
            await asyncio.wait_for(self.sem.acquire(), self.cho)
        finally:
            self.dang_cho -= 1
        try:
            if self.ranh:
                c = self.ranh.pop()
            else:
                self.co += 1
                try:
                    c = await self.mo()
                except BaseException:
                    self.co -= 1
                    raise
            try:
                yield c
            finally:
                if c.hong:
                    c.dong()
                    self.co -= 1
                else:
                    self.ranh.append(c)
        finally:
            self.sem.release()

    def so_lieu(self):
        return {"mo": self.co, "ranh": len(self.ranh), "cho": self.dang_cho}

    async def dong(self):
        while self.ranh:
            self.ranh.pop().dong()
            self.co -= 1
