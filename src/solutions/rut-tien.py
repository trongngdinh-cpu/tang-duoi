class KhongDuTien(Exception):
    pass


def rut(so_du, tien):
    if tien <= 0:
        raise ValueError("số tiền phải lớn hơn 0")
    if tien > so_du:
        raise KhongDuTien(f"còn thiếu {tien - so_du}")
    return so_du - tien
