def gom(ds: list[tuple[str, str]]) -> dict[str, list[str]]:
    ra: dict[str, list[str]] = {}  #: Biến bắt đầu rỗng thì công cụ kiểm kiểu không đoán được bên trong chứa gì, nên ghi rõ.
    for nhom, ten in ds:
        ra.setdefault(nhom, []).append(ten)  #: `setdefault` lấy list của nhóm, chưa có thì tạo rồi lấy. Gộp hai việc "kiểm tra" và "thêm" thành một dòng.
    return ra
