def it_ton(luoi):
    f = [float("inf")] * len(luoi[0])  #: Chỉ giữ một hàng thay vì cả bảng.
    f[0] = 0
    for hang in luoi:
        for j, x in enumerate(hang):
            f[j] = x + (min(f[j], f[j - 1]) if j else f[j])  #: `f[j]` lúc này còn là giá trị của hàng trên, `f[j - 1]` là ô bên trái vừa tính. Tới ô này chỉ có hai đường đó.
    return f[-1]
