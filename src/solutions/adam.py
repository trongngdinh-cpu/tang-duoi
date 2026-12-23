import numpy as np

class Adam:
    def __init__(self, lr=1e-3, b1=0.9, b2=0.999, eps=1e-8, decay=0.0):
        self.lr, self.b1, self.b2, self.eps, self.decay = lr, b1, b2, eps, decay
        self.m = self.v = 0.0  #: Bắt đầu bằng số 0, tự thành mảng ở bước đầu nhờ broadcasting.
        self.t = 0

    def buoc(self, w, g):
        self.t += 1  #: Đếm bước, cần cho phần sửa lệch.
        self.m = self.b1 * self.m + (1 - self.b1) * g  #: Đà.
        self.v = self.b2 * self.v + (1 - self.b2) * g * g  #: Độ gắt.
        m = self.m / (1 - self.b1 ** self.t)  #: Sửa lệch vào **biến riêng**. Ghi đè lên `self.m` thì các bước sau sai hết.
        v = self.v / (1 - self.b2 ** self.t)
        return w - self.lr * m / (np.sqrt(v) + self.eps) - self.lr * self.decay * w  #: Phần thứ hai chia theo độ gắt của từng trọng số. Phần cuối là weight decay, trừ thẳng vào `w`, không trộn vào gradient: đó là chữ W trong AdamW.
