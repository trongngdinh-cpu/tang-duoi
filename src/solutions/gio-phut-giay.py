def doi(giay):
    gio = giay // 3600  #: Một giờ có 3600 giây. `//` cho biết chứa được bao nhiêu giờ **trọn**.
    phut = giay % 3600 // 60  #: Đọc từ trái sang: `% 3600` lấy số giây còn dư sau khi bỏ hết giờ trọn, rồi `// 60` đổi phần dư đó ra phút trọn. `%` và `//` cùng độ ưu tiên nên làm từ trái qua phải.
    return f"{gio}:{phut:02}:{giay % 60:02}"  #: `giay % 60` là số giây lẻ. `:02` nghĩa là in ít nhất 2 chữ số, thiếu thì thêm số 0 phía trước, nên 5 thành `05`.
