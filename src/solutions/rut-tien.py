class KhongDuTien(Exception):  #: Loại lỗi riêng, không cần thêm gì. Nhờ có tên riêng, người gọi bắt được đúng trường hợp này mà không bắt nhầm lỗi khác.
    pass


def rut(so_du, tien):
    if tien <= 0:
        raise ValueError("số tiền phải lớn hơn 0")  #: Người gọi đưa số vô lý thì dùng `ValueError` có sẵn. Thiếu tiền là chuyện khác nên dùng loại riêng.
    if tien > so_du:
        raise KhongDuTien(f"còn thiếu {tien - so_du}")
    return so_du - tien
