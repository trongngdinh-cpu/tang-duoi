class Moc:
    def __init__(self, so_tay, ten):
        self.so_tay = so_tay
        self.ten = ten

    def __enter__(self):
        self.so_tay.append(f"vào {self.ten}")
        return self  #: Thứ trả về ở đây là thứ đứng sau chữ `as`.

    def __exit__(self, *loi):  #: `*loi` nhận cả ba tham số báo lỗi mà không dùng. Hàm không trả về gì, tức là `None`, nên lỗi trong khối vẫn đi ra bình thường. Dòng ghi bên dưới chạy trong cả hai trường hợp.
        self.so_tay.append(f"ra {self.ten}")
