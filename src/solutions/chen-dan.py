def chen(ds):
    for i in range(1, len(ds)):  #: Bắt đầu từ 1, vì một phần tử thì luôn coi như đã xếp.
        x, j = ds[i], i  #: Cầm số thứ `i` lên. `j` là ô trống đang tìm chỗ.
        while j > 0 and ds[j - 1] > x:  #: Chưa tới đầu dãy, và số bên trái lớn hơn hẳn. Hỏi `j > 0` trước để `ds[-1]` không bị đọc nhầm thành phần tử cuối.
            ds[j] = ds[j - 1]  #: Đẩy số bên trái sang phải một ô.
            j -= 1
        ds[j] = x  #: Ngoài `while`: đặt số đang cầm vào ô trống.
    return ds
