import json

class Kho:
    def __init__(self, file):
        self.file, self.d = file, {}  #: File là nơi giữ lâu dài, dict là bản trong bộ nhớ để đọc nhanh.
        file.seek(0)  #: Về đầu file rồi đọc lại toàn bộ nhật ký, dựng lại trạng thái.
        for dong in file:
            self._ap(json.loads(dong))  #: Dùng lại đúng hàm áp dụng lúc ghi, nên hai đường luôn khớp nhau.

    def _ap(self, muc):  #: Áp một mục lên dict.
        self.d.pop(muc[0], None)  #: Bỏ giá trị cũ, nếu có.
        if len(muc) == 2:  #: Hai phần là ghi. Một phần là **xóa**, nên không thêm lại.
            self.d[muc[0]] = muc[1]

    def _them(self, muc):
        self.file.seek(0, 2)  #: Nhảy tới cuối file. Không bao giờ sửa phần đã ghi.
        self.file.write(json.dumps(muc, ensure_ascii=False) + "\n")  #: Ghi file trước, đổi bộ nhớ sau. Mất điện ở giữa thì file vẫn là sự thật.
        self._ap(muc)

    def ghi(self, k, v):
        self._them([k, v])

    def doc(self, k):
        return self.d.get(k)

    def xoa(self, k):  #: Xóa cũng là **ghi thêm** một dòng, gọi là *tombstone*.
        self._them([k])

    def don(self, file_moi):  #: Viết lại sang file mới, chỉ gồm giá trị hiện tại, bỏ hết lịch sử.
        for k, v in self.d.items():
            file_moi.write(json.dumps([k, v], ensure_ascii=False) + "\n")
        self.file = file_moi
