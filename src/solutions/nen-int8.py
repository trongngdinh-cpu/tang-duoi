def nen(ws):
    lon = max((abs(w) for w in ws), default=0)  #: `default=0` để list rỗng không làm `max` báo lỗi.
    if lon == 0:  #: Toàn số 0 thì bước cũng bằng 0, chia sẽ lỗi. Xử lý riêng.
        return 1.0, [0] * len(ws), 0.0
    buoc = lon / 127  #: Trọng số lớn nhất được đặt vào 127, số lớn nhất của int8. Mọi số khác co theo cùng tỉ lệ.
    q = [round(w / buoc) for w in ws]
    return buoc, q, max(abs(w - v * buoc) for w, v in zip(ws, q))  #: Nhân ngược lại rồi đo chỗ lệch xa nhất. Một trọng số khổng lồ làm `buoc` to ra, và mọi số nhỏ mất chi tiết.
