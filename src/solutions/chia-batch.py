def chia(ds, k):
    ra = []
    for i in range(0, len(ds), k):  #: Nhảy từng bước `k`: 0, k, 2k... Mỗi số là chỗ bắt đầu của một batch.
        ra.append(ds[i:i + k])  #: Cắt vượt quá cuối list không gây lỗi, Python lấy tới đâu hết tới đó. Nhờ vậy batch cuối thiếu người không cần xử lý riêng.
    return ra
