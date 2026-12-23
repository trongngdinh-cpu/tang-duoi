def binary_search(a, x):
    lo, hi = 0, len(a) - 1  #: Cả hai đầu đều thuộc vùng tìm. Dãy rỗng thì `hi = -1`, vòng lặp không chạy, trả về -1.
    while lo <= hi:  #: Còn ít nhất một ô chưa xem. Viết `<` thì bỏ sót ô cuối cùng.
        mid = (lo + hi) // 2  #: Ô giữa, làm tròn xuống.
        if a[mid] == x:  #: Tìm thấy.
            return mid
        if a[mid] < x:
            lo = mid + 1  #: Ô giữa nhỏ hơn: nó và mọi ô bên trái đều bị loại. Cộng 1 để chắc chắn vùng nhỏ đi.
        else:
            hi = mid - 1  #: Đối xứng.
    return -1  #: Vùng tìm đã rỗng.
