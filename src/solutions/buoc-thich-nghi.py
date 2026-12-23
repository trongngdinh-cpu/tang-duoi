import numpy as np

def xuong_an_toan(f, grad, w, buoc=200):
    for _ in range(buoc):
        g = grad(w)
        g2 = (g * g).sum()
        if g2 ** 0.5 < 1e-8:  #: Dốc gần bằng 0 thì coi như đã tới đáy.
            break
        lr, nay = 1.0, f(w)
        while f(w - lr * g) > nay - 0.5 * lr * g2 and lr > 1e-20:  #: Bước dài mà không giảm đủ thì chia đôi rồi thử lại. Không ai phải đoán learning rate.
            lr /= 2
        w = w - lr * g
    return w
