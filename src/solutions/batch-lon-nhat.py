def batch_lon_nhat(vua, toi_da):
    lo, hi = 1, toi_da
    tot_nhat = 0
    while lo <= hi:
        mid = (lo + hi) // 2
        if vua(mid):
            tot_nhat = mid
            lo = mid + 1
        else:
            hi = mid - 1
    return tot_nhat
