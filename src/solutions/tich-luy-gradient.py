def mot_buoc(X, y, loss_grad, buoc, vua):
    tong, loss = {}, 0.0
    for i in range(0, len(X), vua):
        lo = X[i:i + vua]
        L, g = loss_grad(lo, y[i:i + vua])
        k = len(lo) / len(X)
        loss += k * L
        for ten in g:
            tong[ten] = tong.get(ten, 0) + k * g[ten]
    buoc(tong)
    return loss
