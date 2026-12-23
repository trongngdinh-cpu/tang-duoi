import numpy as np

def bptt(x, Wx, Wh, G):
    T, a = G.shape
    h = np.zeros((T + 1, a))
    for t in range(T):
        h[t + 1] = np.tanh(x[t] @ Wx + h[t] @ Wh)  #: Lượt đi phải cất lại mọi trạng thái.
    dWx, dWh, sau = np.zeros_like(Wx), np.zeros_like(Wh), np.zeros(a)
    for t in reversed(range(T)):
        d = (G[t] + sau) * (1 - h[t + 1] ** 2)  #: Lỗi của bước này cộng với lỗi truyền về từ bước sau.
        dWx += np.outer(x[t], d)
        dWh += np.outer(h[t], d)
        sau = d @ Wh.T  #: Mỗi bước lùi lại nhân với `Wh` thêm một lần. Đây là chỗ gradient teo đi hoặc nổ.
    return dWx, dWh
