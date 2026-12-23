class TaiKhoan:
    def __init__(self, chu, so_du=0):  #: `so_du=0` để mở tài khoản không cần nạp tiền ngay.
        self.chu = chu
        self.so_du = so_du
        self.lich_su = []  #: List tạo **trong** `__init__` nên mỗi tài khoản có list riêng. Đặt ở thân class thì mọi tài khoản dùng chung một list.

    def nap(self, tien):  #: Mọi luật nằm trong method, người dùng class không cách nào quên kiểm tra.
        if tien <= 0:
            raise ValueError("số tiền phải lớn hơn 0")  #: Báo lỗi **trước khi** đổi bất cứ thứ gì. Nhờ vậy số dư chắc chắn còn nguyên.
        return self._doi(tien)  #: Phần việc chung được gom vào một chỗ.

    def rut(self, tien):
        if tien <= 0 or tien > self.so_du:  #: Hai điều sai gộp lại: số tiền vô lý, hoặc quá số dư.
            raise ValueError("không rút được số tiền này")
        return self._doi(-tien)  #: Rút là nạp một số âm.

    def _doi(self, tien):  #: Gạch dưới đầu tên: chỉ dùng bên trong class.
        self.so_du += tien
        self.lich_su.append(tien)  #: Vì mọi thay đổi đều đi qua đây nên lịch sử không bao giờ thiếu.
        return self.so_du
