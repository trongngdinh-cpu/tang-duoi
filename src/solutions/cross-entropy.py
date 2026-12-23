import numpy as np

def cross_entropy(z, y):
    n = len(z)
    z = z - z.max(axis=1, keepdims=True)  #: Trừ số lớn nhất của từng hàng. Softmax không đổi, nhưng `exp` không bao giờ tràn.
    logp = z - np.log(np.exp(z).sum(axis=1, keepdims=True))  #: Log của softmax, tính thẳng: điểm số trừ log của tổng exp. Không đi qua softmax rồi mới lấy log, vì có thể gặp log của 0.
    hang = np.arange(n)  #: 0, 1, 2, ... để ghép với `y` thành từng cặp (hàng, cột).
    g = np.exp(logp)  #: Xác suất.
    g[hang, y] -= 1  #: Gradient theo điểm số là "xác suất trừ đáp án". Đáp án là 1 ở lớp đúng và 0 ở nơi khác, nên chỉ cần trừ 1 ở lớp đúng.
    return float(-logp[hang, y].mean()), g / n  #: Lấy ô của lớp đúng ở mỗi hàng, đổi dấu, trung bình. Gradient cũng chia n.
