import numpy as np

def lstm(x, h, c, W, U, b):
    i, f, g, o = np.split(x @ W + h @ U + b, 4, axis=1)  #: Một phép nhân cho ra cả bốn phần: cổng vào, cổng quên, nội dung mới, cổng ra.
    mo = lambda z: 1 / (1 + np.exp(-z))
    c = mo(f) * c + mo(i) * np.tanh(g)  #: Nhớ cũ nhân với cổng quên, **cộng** thêm phần mới. Nhờ phép cộng mà gradient đi được xa.
    return mo(o) * np.tanh(c), c  #: Chỉ để lộ ra ngoài phần mà cổng ra cho phép.
