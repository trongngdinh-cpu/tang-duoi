def khac_bit(a, b):
    x, dem = a ^ b, 0  #: `^` cho ra 1 ở đúng những cột mà hai số khác nhau. Còn lại chỉ là đếm số 1.
    while x:
        dem += x % 2
        x //= 2
    return dem
