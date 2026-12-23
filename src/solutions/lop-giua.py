from functools import partial

def xep(xu_ly, lop):
    f = xu_ly
    for l in reversed(lop):
        f = partial(l, tiep=f)
    return f


def do_gio(dong_ho, so_tay):
    def lop(yeu_cau, tiep):
        dau, ok = dong_ho(), False
        try:
            ra = tiep(yeu_cau)
            ok = True
            return ra
        finally:
            so_tay.append((yeu_cau["duong"], dong_ho() - dau, ok))
    return lop
