def do(dong, dong_ho):
    bat_dau, dau, cuoi, n = dong_ho(), None, None, 0
    for m in dong:
        if m:
            cuoi = dong_ho()
            dau = cuoi if dau is None else dau  #: Thời gian tới mẩu đầu tiên là thứ người dùng cảm thấy.
            n += 1
        yield m  #: Hàm này vừa đo vừa chuyển tiếp, nên không làm chậm dòng chữ.
    if dau is None:
        return None, 0.0
    return round(dau - bat_dau, 3), round((n - 1) / (cuoi - dau), 3) if n > 1 and cuoi > dau else 0.0  #: Tốc độ tính trên các khoảng **giữa** các mẩu, nên lấy n - 1.
