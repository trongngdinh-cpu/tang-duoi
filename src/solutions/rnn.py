import numpy as np

def rnn(x, dai, Wx, Wh, b):
    n, T, _ = x.shape
    h, H = np.zeros((n, len(b))), np.zeros((n, T, len(b)))
    for t in range(T):
        moi, song = np.tanh(x[:, t] @ Wx + h @ Wh + b), (t < dai)[:, None]
        h, H[:, t] = np.where(song, moi, h), np.where(song, moi, 0)
    return H, h
