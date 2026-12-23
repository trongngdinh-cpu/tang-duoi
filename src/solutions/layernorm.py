import numpy as np

def chuan(x, gamma, beta=None, eps=1e-5):
    if beta is None:
        return gamma * x / np.sqrt((x ** 2).mean(axis=-1, keepdims=True) + eps)  #: RMSNorm chỉ chia cho độ lớn, không trừ trung bình. Rẻ hơn mà chất lượng gần như nhau.
    tb, ps = x.mean(axis=-1, keepdims=True), x.var(axis=-1, keepdims=True)  #: Tính trên **từng mẫu**, nên batch chỉ có một câu vẫn dùng được.
    return gamma * (x - tb) / np.sqrt(ps + eps) + beta
