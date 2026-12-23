import numpy as np

def rnn(x, dai, Wx, Wh, b):
    n, T, _ = x.shape  #: Số câu, độ dài tối đa, số đặc trưng.
    h, H = np.zeros((n, len(b))), np.zeros((n, T, len(b)))  #: Trạng thái hiện tại của mỗi câu, và nơi lưu trạng thái ở mọi bước.
    for t in range(T):
        moi, song = np.tanh(x[:, t] @ Wx + h @ Wh + b), (t < dai)[:, None]  #: Trạng thái mới cho cả batch, và những câu còn chưa hết ở bước này.
        h, H[:, t] = np.where(song, moi, h), np.where(song, moi, 0)  #: Câu đã hết thì giữ nguyên `h` cũ, để phần đệm không làm hỏng bản tóm tắt.
    return H, h
