def buoc_dau(w, g, lr, wd, kieu, b1=0.9, b2=0.999, eps=1e-8):
    if kieu == "l2":
        g = g + wd * w
    else:
        w = w - lr * wd * w
    m, v = (1 - b1) * g / (1 - b1), (1 - b2) * g * g / (1 - b2)
    return w - lr * m / (v ** 0.5 + eps)
