def tao_may_dem(buoc=1):
    dem = 0

    def tang():
        nonlocal dem  #: Không có dòng này thì `dem += buoc` bị coi là tạo tên mới trong `tang`, và báo lỗi vì đọc nó trước khi gán.
        dem += buoc
        return dem
    return tang  #: Trả về chính cái hàm, không có ngoặc. Nó mang theo `dem` và `buoc` của riêng lần gọi này, nên hai máy đếm không lẫn nhau.
