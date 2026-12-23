def gb(tham_so, bit, nhom, bit_he_so=16):
    b = bit + bit_he_so / nhom  #: Mỗi nhóm số dùng chung một hệ số co giãn, và hệ số đó cũng tốn chỗ. Nhóm nhỏ thì chính xác hơn mà nặng hơn.
    return round(b, 2), round(tham_so * b / 8 / 1e9, 2)
