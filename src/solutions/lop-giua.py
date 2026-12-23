from functools import partial

def xep(xu_ly, lop):
    f = xu_ly
    for l in reversed(lop):  #: Bọc từ trong ra ngoài, nên lớp đầu danh sách nằm ngoài cùng và chạy trước tiên.
        f = partial(l, tiep=f)
    return f


def do_gio(dong_ho, so_tay):
    def lop(yeu_cau, tiep):
        dau, ok = dong_ho(), False
        try:
            ra = tiep(yeu_cau)
            ok = True
            return ra
        finally:  #: `finally` để yêu cầu bị lỗi vẫn được ghi lại thời gian.
            so_tay.append((yeu_cau["duong"], dong_ho() - dau, ok))
    return lop
