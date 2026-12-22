def khac_bit(a, b):
    x, dem = a ^ b, 0
    while x:
        dem += x % 2
        x //= 2
    return dem
