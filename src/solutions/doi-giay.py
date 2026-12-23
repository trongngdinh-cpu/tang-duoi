giay = int(input())
gio = giay // 3600  #: Lấy ra số giờ trọn vẹn.
con_lai = giay % 3600  #: Phần chưa đủ một giờ. Các bước sau chỉ làm việc trên phần này.
phut = con_lai // 60
giay = con_lai % 60  #: Dùng lại tên `giay` cho phần dư cuối cùng. Được phép, vì số ban đầu không cần nữa.
print(f"{gio} giờ {phut} phút {giay} giây")
