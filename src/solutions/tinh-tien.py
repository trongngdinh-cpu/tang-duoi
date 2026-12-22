def tinh_tien(gia, so_luong=1, giam=0):
    if so_luong < 1 or not 0 <= giam <= 100:
        return None
    return gia * so_luong * (100 - giam) // 100
