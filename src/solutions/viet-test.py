def kiem_tra(ham):
    truong_hop = [  #: Gom mọi trường hợp vào một danh sách: đầu vào, và đáp án đúng.
        ([3, 9, 4], 9),  #: Lớn nhất ở **giữa**.
        ([8, 2], 8),  #: Lớn nhất ở **đầu**: bắt hàm quên phần tử đầu.
        ([1, 5], 5),  #: Lớn nhất ở **cuối**: bắt hàm dừng sớm.
        ([-5, -2, -9], -2),  #: Toàn số âm: bắt hàm khởi đầu bằng `lon = 0`.
        ([7], 7),  #: Một phần tử.
        ([], None),  #: Rỗng.
    ]
    for ds, dung in truong_hop:  #: Chạy từng trường hợp qua cùng một khuôn.
        ban_chep = list(ds)  #: Giữ một bản để biết hàm có lén sửa list không.
        try:  #: Hàm sai có thể ném lỗi, mà bộ kiểm tra thì không được chết theo.
            kq = ham(ds)
        except Exception:  #: Ở đây bắt mọi lỗi là hợp lý: lỗi gì cũng nghĩa là hàm sai.
            return False
        if kq != dung or ds != ban_chep:  #: Sai kết quả, hoặc đã sửa list của người gọi.
            return False
    return True  #: Qua hết mới tới được đây.
