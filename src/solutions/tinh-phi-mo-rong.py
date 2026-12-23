class TinhPhi:
    def __init__(self):
        self.ham = {}

    def dang_ky(self, loai, ham=None):
        def ghi(f):  #: Hàm này nhận hàm tính phí, ghi vào sổ, rồi trả lại chính nó, nên dùng làm decorator được.
            self.ham[loai] = f
            return f
        return ghi(ham) if ham else ghi  #: Hai cách gọi: đưa hàm vào luôn thì ghi ngay, không đưa thì trả về decorator chờ nhận hàm.

    def tinh(self, loai, kg):
        return self.ham[loai](kg)  #: Thêm loại phí mới không phải sửa dòng này. So với một dãy `if`, đây là phần không bao giờ phải mở lại.
