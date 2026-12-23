def khac(cu, moi):
    da_xoa = {ma: ten for ten, ma in cu.items() if ten not in moi}  #: Đảo dict: từ nội dung tra ra tên. Chỉ lấy các file không còn trong bản mới.
    ra = {}
    for ten, ma in moi.items():
        if ten not in cu:
            ra[ten] = f"đổi tên từ {da_xoa.pop(ma)}" if ma in da_xoa else "thêm"  #: File mới mà nội dung giống hệt một file vừa mất thì là đổi tên. `pop` lấy nó ra khỏi danh sách mất, để không báo xóa thêm lần nữa.
        elif cu[ten] != ma:
            ra[ten] = "sửa"
    for ten in da_xoa.values():
        ra[ten] = "xóa"
    return ra
