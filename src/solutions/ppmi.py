import numpy as np

def ppmi(M, a=1.0):
    p, hang = M / M.sum(), M.sum(axis=1) / M.sum()
    cot = M.sum(axis=0) ** a
    ky_vong = hang[:, None] * (cot / cot.sum())  #: Nếu hai từ không liên quan thì chúng gặp nhau bao nhiêu.
    ra, k = np.zeros_like(p), M > 0
    ra[k] = np.log(p[k] / ky_vong[k])  #: Gặp nhau nhiều hơn mức đó thì log dương. Số âm bỏ đi, vì "hiếm khi gặp" cần rất nhiều dữ liệu mới đo được.
    return np.maximum(ra, 0)
