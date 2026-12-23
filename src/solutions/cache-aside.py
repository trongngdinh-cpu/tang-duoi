import asyncio

class Cache:
    def __init__(self, dong_ho, ttl, cu_them=0):
        self.dong_ho, self.ttl, self.cu_them = dong_ho, ttl, cu_them
        self.kho, self.dang = {}, {}

    def _lay_lai(self, khoa, tinh):
        if khoa not in self.dang:
            async def viec():
                toi = asyncio.current_task()
                try:
                    v = await tinh()
                    if self.dang.get(khoa) is toi:
                        self.kho[khoa] = v, self.dong_ho()
                    return v
                finally:
                    if self.dang.get(khoa) is toi:
                        del self.dang[khoa]

            t = self.dang[khoa] = asyncio.create_task(viec())
            t.add_done_callback(lambda t: t.cancelled() or t.exception())
        return self.dang[khoa]

    async def lay(self, khoa, tinh):
        if khoa in self.kho:
            v, luc = self.kho[khoa]
            tuoi = self.dong_ho() - luc
            if tuoi < self.ttl:
                return v
            if tuoi < self.ttl + self.cu_them:
                self._lay_lai(khoa, tinh)
                return v
        return await asyncio.shield(self._lay_lai(khoa, tinh))

    def xoa(self, khoa):
        self.kho.pop(khoa, None)
        self.dang.pop(khoa, None)
