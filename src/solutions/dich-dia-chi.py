def dich(bang, dia_chi, trang):
    so, lech = divmod(dia_chi, trang)  #: `divmod` cho cả thương và dư: ở trang nào, và cách đầu trang bao xa.
    if so not in bang:  #: Trang chưa có trong bảng: hệ điều hành thật sẽ dừng chương trình ở đây (*page fault*).
        raise MemoryError(f"trang {so}")
    return bang[so] * trang + lech  #: Chỉ số trang đổi, còn khoảng cách tới đầu trang giữ nguyên.
