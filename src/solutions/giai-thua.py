def giai_thua(n):
    if n == 0:  #: Trường hợp dừng. Viết `n == 1` thì `giai_thua(0)` sẽ chạy xuống âm mãi và chết vì `RecursionError`.
        return 1  #: `0! = 1` theo định nghĩa. Nhờ vậy `1! = 1 × 0!` ra đúng 1.
    return n * giai_thua(n - 1)  #: Nhìn thẳng từ công thức: `n! = n × (n-1)!`. Tin là hàm tính đúng cho `n - 1`, chỉ việc nhân thêm `n`.
