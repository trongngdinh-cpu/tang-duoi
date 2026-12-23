import json

class Ben:
    def __init__(self, doc, ghi):
        self.cu, self.ghi, self.i, self.tu_nhat_ky = doc(), ghi, 0, 0  #: Đọc nhật ký cũ một lần lúc mở. `i` là đang ở bước thứ mấy.

    def khoa(self, ten):  #: Khóa chống trùng: cố định cho mỗi bước, chạy lại vẫn ra đúng khóa đó.
        return f"{ten}#{self.i + 1}"

    def buoc(self, ten, f):
        if self.i < len(self.cu):  #: Bước này đã có trong nhật ký.
            dong = self.cu[self.i]
            if dong["ten"] != ten:  #: Tên không khớp nghĩa là code đã đổi, hoặc rẽ nhánh khác lần trước. Phải dừng, không được trả nhầm kết quả.
                raise RuntimeError(f"bước {self.i + 1} là {ten!r} nhưng nhật ký ghi {dong['ten']!r}")
            self.i += 1
            self.tu_nhat_ky += 1
            return dong["kq"]  #: Lấy kết quả cũ, không chạy lại.
        kq = json.loads(json.dumps(f()))  #: Đổi qua JSON rồi đổi lại ngay, để lần đầu và lần chạy lại nhận **cùng một kiểu** dữ liệu.
        self.ghi({"ten": ten, "kq": kq})  #: Ghi xong rồi mới đi tiếp.
        self.i += 1
        return kq
