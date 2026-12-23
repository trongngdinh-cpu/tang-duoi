def mot_buoc(X, y, loss_grad, buoc, vua):
    tong, loss = {}, 0.0
    for i in range(0, len(X), vua):  #: Cắt batch lớn thành các phần vừa bộ nhớ.
        lo = X[i:i + vua]
        L, g = loss_grad(lo, y[i:i + vua])
        k = len(lo) / len(X)  #: Trọng số của phần này theo **số mẫu**. Phần cuối bị lẻ thì tự nhiên nhẹ hơn.
        loss += k * L
        for ten in g:
            tong[ten] = tong.get(ten, 0) + k * g[ten]  #: Cộng dồn gradient, chưa chỉnh gì cả.
    buoc(tong)  #: Đủ hết các phần rồi mới chỉnh trọng số **một** lần.
    return loss
