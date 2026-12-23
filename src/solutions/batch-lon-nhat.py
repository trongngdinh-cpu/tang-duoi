def batch_lon_nhat(vua, toi_da):
    lo, hi = 1, toi_da
    tot_nhat = 0
    while lo <= hi:
        mid = (lo + hi) // 2
        if vua(mid):  #: `vua(mid)` thử chạy thật nên rất đắt. Binary Search chỉ gọi nó khoảng 10 lần cho 1 000 khả năng.
            tot_nhat = mid  #: Vừa thì ghi lại rồi thử lớn hơn. Không ghi thì lúc ra khỏi vòng không biết đáp án nào đã được.
            lo = mid + 1
        else:
            hi = mid - 1
    return tot_nhat
