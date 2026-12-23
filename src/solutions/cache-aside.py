import asyncio

class Cache:
    def __init__(self, dong_ho, ttl, cu_them=0):
        self.dong_ho, self.ttl, self.cu_them = dong_ho, ttl, cu_them
        self.kho, self.dang = {}, {}  #: `kho` giữ giá trị và lúc lấy. `dang` giữ các việc đang đi lấy.

    def _lay_lai(self, khoa, tinh):
        if khoa not in self.dang:  #: Chưa ai đi lấy khóa này thì mình cử một người đi. Những người khác dùng chung người đó.
            async def viec():
                toi = asyncio.current_task()
                try:
                    v = await tinh()
                    if self.dang.get(khoa) is toi:  #: Chỉ ghi nếu mình vẫn là người được cử. Bị xóa khóa giữa chừng thì bỏ, để không ghi đè dữ liệu cũ lên.
                        self.kho[khoa] = v, self.dong_ho()
                    return v
                finally:
                    if self.dang.get(khoa) is toi:
                        del self.dang[khoa]

            t = self.dang[khoa] = asyncio.create_task(viec())
            t.add_done_callback(lambda t: t.cancelled() or t.exception())  #: Đọc lỗi của task chạy nền, để Python không cảnh báo là lỗi bị bỏ quên.
        return self.dang[khoa]

    async def lay(self, khoa, tinh):
        if khoa in self.kho:
            v, luc = self.kho[khoa]
            tuoi = self.dong_ho() - luc
            if tuoi < self.ttl:  #: Còn mới: trả luôn.
                return v
            if tuoi < self.ttl + self.cu_them:  #: Hơi cũ: trả bản cũ ngay, và cử người đi lấy bản mới ở phía sau.
                self._lay_lai(khoa, tinh)
                return v
        return await asyncio.shield(self._lay_lai(khoa, tinh))  #: Một người chờ mà bỏ cuộc thì không được hủy luôn việc của những người còn lại.

    def xoa(self, khoa):  #: Xóa cả giá trị lẫn việc đang đi lấy, vì kết quả sắp về có thể đã cũ.
        self.kho.pop(khoa, None)
        self.dang.pop(khoa, None)
