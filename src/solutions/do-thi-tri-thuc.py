import re

class DoThi:
    def __init__(self, ten_khac=None):
        self.doi = {k.lower(): v for k, v in (ten_khac or {}).items()}  #: Bảng tên gọi khác → tên chính.
        self.ten, self.canh, self.vi, self.ke = {}, [], {}, {}  #: `ten`: khóa → tên hiển thị. `canh`: danh sách cạnh. `vi`: cạnh đã có nằm ở đâu. `ke`: mỗi nút có những cạnh nào.

    def _khoa(self, t):
        t = t.strip()
        return self.doi.get(t.lower(), t).lower()  #: Mọi cách gọi của cùng một thứ đều về **một** khóa.

    def _nut(self, t):  #: Tạo nút nếu chưa có, giữ cách viết đầu tiên làm tên hiển thị.
        t = t.strip()
        k = self._khoa(t)
        self.ten.setdefault(k, self.doi.get(t.lower(), t))
        self.ke.setdefault(k, [])
        return k

    def them(self, a, quan_he, b, cau):
        khoa = self._nut(a), quan_he, self._nut(b)
        if khoa not in self.vi:  #: Bộ ba mới thì tạo cạnh. Đã có thì chỉ ghi thêm câu làm bằng chứng.
            self.vi[khoa] = len(self.canh)
            for x in dict.fromkeys((khoa[0], khoa[2])):
                self.ke[x].append(len(self.canh))
            self.canh.append((khoa, []))
        self.canh[self.vi[khoa]][1].append(cau)

    def nut_trong(self, hoi):
        moi = sorted([*self.ten, *(k for k in self.doi if self._khoa(k) in self.ten)], key=len, reverse=True)  #: Thử tên dài trước, để "Đại học Thủy lợi" không bị cắt thành "Thủy lợi".
        if not moi:
            return []
        mau = rf"(?<!\w)(?:{'|'.join(map(re.escape, moi))})(?!\w)"  #: Chỉ khớp trọn từ, không khớp giữa chừng một từ khác.
        return list(dict.fromkeys(self.ten[self._khoa(m[0])] for m in re.finditer(mau, hoi.lower())))

    def quanh(self, nut, buoc=2, tran=50):
        lop = [self._khoa(n) for n in nut if self._khoa(n) in self.ten]  #: BFS: lớp đầu tiên là các nút tìm thấy trong câu hỏi.
        dau, thay, ra = set(lop), set(lop), []
        for _ in range(buoc):
            moi, ids = [], set()
            for u in lop:
                if u not in dau and len(self.ke[u]) >= tran:  #: Nút quá đông bạn (như "Việt Nam") mà không phải điểm xuất phát thì không đi xuyên qua, vì sẽ kéo theo cả thế giới.
                    continue
                for i in self.ke[u]:
                    if i not in ra:
                        ids.add(i)
                    (a, _, b), _ = self.canh[i]
                    v = b if u == a else a  #: Đầu bên kia của cạnh.
                    if v not in thay:
                        thay.add(v)
                        moi.append(v)
            ra += sorted(ids)  #: Trả các cạnh theo từng lớp, gần trước xa sau.
            lop = moi
        return [(self.ten[a], q, self.ten[b], cau) for (a, q, b), cau in (self.canh[i] for i in ra)]
