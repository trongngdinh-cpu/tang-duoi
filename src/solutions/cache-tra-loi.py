import asyncio
import re

class Nho:
    def __init__(self, nhung, model, nguong=0.95, han=3600):
        self.nhung, self.model, self.nguong, self.han = nhung, model, nguong, han
        self.kho, self.dang, self.trung, self.truot = {}, {}, 0, 0

    async def hoi(self, nhom, cau, luc):
        v, so = self.nhung(cau), sorted(re.findall(r"\d+", cau))  #: Hai câu gần y hệt nhưng khác con số thì là hai câu hỏi khác nhau.
        hop = [(sum(a * b for a, b in zip(u, v)), t) for u, s, t, l in self.kho.get(nhom, []) if luc - l < self.han and s == so]  #: Chỉ tìm trong nhóm của người này, còn hạn, và cùng bộ số.
        if hop:
            diem, t = max(hop, key=lambda x: x[0])
            if diem >= self.nguong:
                self.trung += 1
                return t
        khoa = nhom, cau
        if khoa in self.dang:  #: Câu này đang được hỏi dở thì đợi chung, không hỏi thêm lần nữa.
            self.trung += 1
        else:
            self.truot += 1
            self.dang[khoa] = asyncio.create_task(self._goi(khoa, v, so, luc))
        return await asyncio.shield(self.dang[khoa])  #: `shield` để một người bỏ đi không làm hủy câu trả lời mà người khác đang đợi.

    async def _goi(self, khoa, v, so, luc):
        try:
            t = await self.model(khoa[1])
            self.kho.setdefault(khoa[0], []).append((v, so, t, luc))
            return t
        finally:
            del self.dang[khoa]
