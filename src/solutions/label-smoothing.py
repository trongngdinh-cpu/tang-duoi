import numpy as np

def loss_mem(logits, y, eps):
    s = logits - logits.max(axis=1, keepdims=True)
    lp = s - np.log(np.exp(s).sum(axis=1, keepdims=True))
    return float(-((1 - eps) * lp[np.arange(len(y)), y] + eps * lp.mean(axis=1)).mean())  #: Phần lớn điểm vẫn dành cho nhãn đúng, một chút chia đều cho mọi lớp. Mô hình bớt chắc chắn quá mức.
