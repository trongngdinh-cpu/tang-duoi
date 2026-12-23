import numpy as np

def hang(dW, giu=0.95):
    U, S, Vt = np.linalg.svd(dW, full_matrices=False)  #: Lấy phần **thay đổi** của trọng số mà tách ra, không phải cả trọng số.
    E = S ** 2
    r = 0 if E.sum() == 0 else min(len(S), int(np.searchsorted(np.cumsum(E) / E.sum(), giu)) + 1)  #: Đếm xem cần bao nhiêu hướng để giữ đủ 95% sự thay đổi. Thường là rất ít, và đó là lý do LoRA dùng được.
    return r, Vt[:r], U[:, :r] * S[:r]
