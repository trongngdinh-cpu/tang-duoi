def gop3(goc, a, b):
    KHONG = object()  #: Một món đồ độc nhất, dùng làm dấu "không có key này". Không dùng `None` được, vì `None` có thể là giá trị thật.
    ra, xung_dot = {}, []
    for k in sorted(goc.keys() | a.keys() | b.keys()):  #: Đi qua mọi key từng xuất hiện ở bất kỳ bản nào. `|` là gộp hai tập.
        g, x, y = (d.get(k, KHONG) for d in (goc, a, b))  #: Lấy giá trị ở ba bản: gốc, A, B.
        if x == y or y == g:  #: Hai bên giống nhau, hoặc B không sửa gì: lấy A.
            v = x
        elif x == g:  #: A không sửa, B có sửa: lấy B.
            v = y
        else:  #: Cả hai cùng sửa và khác nhau: **xung đột**. Giữ bản gốc và báo lại, không tự đoán.
            v = g
            xung_dot.append(k)
        if v is not KHONG:  #: Kết quả là "không có" nghĩa là một bên đã xóa, nên không ghi vào.
            ra[k] = v
    return ra, xung_dot
