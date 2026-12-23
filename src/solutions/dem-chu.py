def dem(chu, ky_tu):
    return chu.lower().count(ky_tu.lower())  #: Đưa **cả hai** về chữ thường. Chỉ đổi một bên thì `"Banana"` và `"A"` vẫn không khớp.
