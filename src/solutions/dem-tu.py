def dem_tu(cau):
    dem = {}  #: Từ là key, số lần là value.
    for tu in cau.lower().split():  #: `lower()` trước để `Mèo` và `mèo` là một. `split()` không ghi gì trong ngoặc thì cắt ở mọi khoảng trắng, kể cả nhiều dấu cách liền nhau.
        dem[tu] = dem.get(tu, 0) + 1  #: Đọc vế phải trước: lấy số lần hiện có, chưa có thì coi là 0, cộng 1. Rồi ghi lại. Viết `dem[tu] += 1` thì từ đầu tiên sẽ báo `KeyError`.
    return dem  #: Câu rỗng thì `split()` ra list rỗng, vòng lặp không chạy, trả về dict rỗng.
