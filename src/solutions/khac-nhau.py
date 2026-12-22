def khac(cu, moi):
    da_xoa = {ma: ten for ten, ma in cu.items() if ten not in moi}
    ra = {}
    for ten, ma in moi.items():
        if ten not in cu:
            ra[ten] = f"đổi tên từ {da_xoa.pop(ma)}" if ma in da_xoa else "thêm"
        elif cu[ten] != ma:
            ra[ten] = "sửa"
    for ten in da_xoa.values():
        ra[ten] = "xóa"
    return ra
