def tim_tren_manh(manh, dieu_kien, khoa_chia):
    doc = [manh[dieu_kien[khoa_chia] % len(manh)]] if khoa_chia in dieu_kien else manh  #: Câu hỏi có khóa chia thì biết ngay dữ liệu nằm ở mảnh nào. Không có thì phải hỏi **mọi** mảnh.
    return [h for m in doc for h in m if all(h.get(k) == v for k, v in dieu_kien.items())], len(doc)  #: Trả về kèm số mảnh đã đọc. Con số này cho thấy chọn khóa chia sai thì mỗi câu hỏi làm phiền cả hệ thống.
