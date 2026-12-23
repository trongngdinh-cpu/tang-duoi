def tich_luy(ds):
    ra, tong = [], 0
    for x in ds:
        tong += x  #: Mỗi tổng mới chỉ là tổng cũ cộng thêm một số. Tính lại `sum(ds[:i])` ở mỗi vòng thì thành O(n²).
        ra.append(tong)
    return ra
