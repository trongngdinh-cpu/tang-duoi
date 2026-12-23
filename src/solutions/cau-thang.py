def so_cach(n, da_tinh=None):
    if da_tinh is None:  #: Sổ ghi nhớ, tạo mới ở lần gọi ngoài cùng rồi truyền xuống các lần gọi con.
        da_tinh = {}
    if n <= 1:
        return 1
    if n not in da_tinh:
        da_tinh[n] = so_cach(n - 1, da_tinh) + so_cach(n - 2, da_tinh)  #: Muốn tới bậc n thì bước cuối là từ bậc n-1 hoặc n-2. Nhờ sổ, mỗi bậc chỉ tính một lần: từ hàng tỉ lần gọi còn khoảng n lần.
    return da_tinh[n]
