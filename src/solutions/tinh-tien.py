def tinh_tien(gia, so_luong=1, giam=0):  #: `gia` bắt buộc phải đưa. Hai tham số kia có mặc định nên bỏ qua được. Tham số có mặc định luôn đứng sau.
    if so_luong < 1 or not 0 <= giam <= 100:  #: Hai điều kiện sai gộp bằng `or`: chỉ cần một cái sai là từ chối.
        return None  #: Thoát sớm với đầu vào vô lý. Phần dưới chỉ còn lo trường hợp hợp lệ.
    return gia * so_luong * (100 - giam) // 100  #: Nhân hết trước rồi mới chia, và dùng `//` nên suốt phép tính chỉ có số nguyên. Viết `gia * (1 - giam / 100)` thì float chen vào và có thể lệch một đồng.
