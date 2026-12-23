from functools import wraps


def dem_lan(f):  #: Nhận hàm gốc.
    @wraps(f)  #: Đề yêu cầu giữ `__name__`, dòng này lo.
    def boc(*args, **kwargs):  #: Nhận mọi kiểu đối số.
        boc.so_lan += 1  #: Hàm cũng là object nên gắn thuộc tính lên được. Tăng **trước** khi gọi, để hàm có lỗi thì vẫn được đếm.
        return f(*args, **kwargs)  #: Trả lại đúng kết quả của hàm gốc.
    boc.so_lan = 0  #: Nằm ngoài `boc`, chạy một lần lúc gắn decorator. Mỗi hàm bị bọc có bộ đếm riêng.
    return boc  #: Không có ngoặc.
