def gb(tham_so, bit, nhom, bit_he_so=16):
    b = bit + bit_he_so / nhom
    return round(b, 2), round(tham_so * b / 8 / 1e9, 2)
