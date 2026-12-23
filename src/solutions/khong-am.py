def khong_am(f):
    def boc(*args, **kwargs):  #: `*args, **kwargs` để bọc được hàm có bất kỳ đối số nào.
        return max(0, f(*args, **kwargs))
    return boc  #: Trả về hàm bọc. Từ đó ai gọi tên cũ là đang gọi `boc`.
