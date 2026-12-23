def k_hay_gap(ds, k):
    dem = {}
    for x in ds:
        dem[x] = dem.get(x, 0) + 1
    return sorted(dem, key=lambda x: (-dem[x], x))[:k]  #: Số lần nhiều hơn đứng trước, bằng nhau thì số nhỏ đứng trước. Đếm là O(n), xếp chỉ trên các giá trị khác nhau.
