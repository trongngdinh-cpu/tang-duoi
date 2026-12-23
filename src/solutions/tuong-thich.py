def gay(cu, moi, chieu):
    S, D = (moi, cu) if chieu == "gui" else (cu, moi)  #: Ai gửi, ai đọc. Lúc đang cập nhật thì bản cũ và bản mới chạy song song.
    loi = []
    for t in sorted(D):
        kieu, bat_buoc = D[t]
        if t in S and S[t][0] != kieu and (S[t][0], kieu) != ("int", "float"):  #: Số nguyên gửi vào chỗ nhận số thực thì vẫn ổn.
            loi.append((t, "đổi kiểu"))
        elif bat_buoc and t not in S:
            loi.append((t, "thiếu"))
        elif bat_buoc and not S[t][1]:
            loi.append((t, "có thể thiếu"))  #: Bên đọc bắt buộc phải có, mà bên gửi có lúc không gửi.
    return loi


def an_toan(cu, moi):
    return not gay(cu, moi, "gui") and not gay(cu, moi, "doc")  #: An toàn khi mới gửi cho cũ và cũ gửi cho mới đều chạy được.
