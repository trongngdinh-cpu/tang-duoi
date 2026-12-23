import numpy as np

def rope(x, bat_dau=0, goc=10000.0):
    T, d = x.shape[-2:]
    g = (bat_dau + np.arange(T))[:, None] * goc ** (-np.arange(0, d, 2) / d)  #: Góc của từng (vị trí, cặp số). `bat_dau` dùng khi sinh chữ có cache: token mới không bắt đầu từ vị trí 0.
    a, b, c, s = x[..., ::2], x[..., 1::2], np.cos(g), np.sin(g)  #: Hai số của mỗi cặp, và cos, sin của góc. Dấu ba chấm nghĩa là "mọi chiều đứng trước".
    y = np.empty(x.shape)
    y[..., ::2], y[..., 1::2] = a * c - b * s, a * s + b * c  #: Xoay rồi đặt lại đúng chỗ xen kẽ.
    return y
