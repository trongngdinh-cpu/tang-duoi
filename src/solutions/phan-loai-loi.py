def xu_ly(e):
    ma, loai = e.get("ma"), e.get("loai")
    mo_ho = e.get("co_hau_qua", False) and not e.get("khoa", False)  #: Việc có hậu quả, như trừ tiền, mà không có khóa chống trùng thì không được thử lại bừa.
    if ma in (400, 404, 422):
        return "dua_model"  #: Lỗi do tham số: chỉ model mới sửa được.
    if ma in (429, 503):
        return "thu_lai"
    if loai in ("qua_gio", "mat_mang") or ma == 408 or (ma is not None and 500 <= ma < 600):
        return "tra_trang_thai" if mo_ho else "thu_lai"  #: Quá giờ là trường hợp mơ hồ: có thể bên kia **đã làm rồi**. Hỏi lại trạng thái trước.
    return "dung"
