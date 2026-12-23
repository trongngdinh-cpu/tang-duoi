import numpy as np

def loss(logits, y, bo_qua=-100):
    k = y != bo_qua  #: Những chỗ đánh dấu `-100` không tính vào loss, ví dụ ô đệm hoặc câu hỏi của người dùng.
    s, t = logits[k], y[k]
    if len(t) == 0:
        return 0.0, 0
    s = s - s.max(axis=-1, keepdims=True)
    lp = s - np.log(np.exp(s).sum(axis=-1, keepdims=True))
    return float(-lp[np.arange(len(t)), t].mean()), len(t)  #: Chia cho số vị trí **thật sự** được tính.
