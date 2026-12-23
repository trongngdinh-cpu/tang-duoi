def tong_chu_so(n):
    tong = 0
    while n > 0:
        tong += n % 10  #: `n % 10` lấy ra chữ số cuối.
        n //= 10  #: `n //= 10` bỏ chữ số cuối đi. Mỗi vòng ngắn đi một chữ số nên chắc chắn dừng.
    return tong
