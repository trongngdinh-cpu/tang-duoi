def suc_cho(hang, ngay):
    def so_ngay(suc):  #: Hàm kiểm: với sức chở này thì mất mấy ngày. Chất lần lượt, đầy thì sang ngày mới.
        dem, dang = 1, 0
        for x in hang:
            if dang + x > suc:
                dem, dang = dem + 1, 0
            dang += x
        return dem

    lo, hi = max(hang), sum(hang)  #: Phải chở nổi kiện nặng nhất, và nhiều nhất là chở hết trong một chuyến.
    while lo < hi:
        giua = (lo + hi) // 2
        if so_ngay(giua) <= ngay:  #: Sức chở lớn hơn thì số ngày không bao giờ tăng. Nhờ tính chất một chiều này mà Binary Search dùng được trên **đáp án**.
            hi = giua
        else:
            lo = giua + 1
    return lo
