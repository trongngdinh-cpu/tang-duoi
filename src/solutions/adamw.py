def buoc_dau(w, g, lr, wd, kieu, b1=0.9, b2=0.999, eps=1e-8):
    if kieu == "l2":
        g = g + wd * w  #: Cách cũ: cộng phần phạt vào gradient. Adam sau đó chia cho độ lớn của gradient, nên phần phạt bị méo đi.
    else:
        w = w - lr * wd * w  #: AdamW: kéo trọng số về 0 **riêng**, không đi qua Adam.
    m, v = (1 - b1) * g / (1 - b1), (1 - b2) * g * g / (1 - b2)  #: Bước đầu tiên, trung bình trượt còn sát 0 nên phải chia bù.
    return w - lr * m / (v ** 0.5 + eps)
