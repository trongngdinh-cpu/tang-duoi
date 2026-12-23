def it_dong(dong, tien):
    f = [0] + [float("inf")] * tien  #: `f[0] = 0`: không cần đồng nào để có 0. Các ô khác là vô cực, nghĩa là "chưa biết cách".
    for t in range(1, tien + 1):  #: Điền từ nhỏ tới lớn.
        for d in dong:  #: Thử từng khả năng cho đồng cuối cùng.
            if d <= t and f[t - d] + 1 < f[t]:  #: Đồng phải vừa, và cách này phải tốt hơn cách đang có.
                f[t] = f[t - d] + 1
    return f[tien] if f[tien] < float("inf") else -1  #: Vẫn là vô cực thì không có cách nào.
