def vi_tri_chen(a, x):
    lo, hi = 0, len(a) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if a[mid] >= x:
            hi = mid - 1
        else:
            lo = mid + 1
    return lo


def dem_so_lan(a, x):
    return vi_tri_chen(a, x + 1) - vi_tri_chen(a, x)  #: Chỗ bắt đầu của số lớn hơn x trừ chỗ bắt đầu của x. Hai lần Binary Search, không phải đếm từng số dù có một triệu số trùng nhau.
