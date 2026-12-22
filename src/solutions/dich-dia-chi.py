def dich(bang, dia_chi, trang):
    so, lech = divmod(dia_chi, trang)
    if so not in bang:
        raise MemoryError(f"trang {so}")
    return bang[so] * trang + lech
