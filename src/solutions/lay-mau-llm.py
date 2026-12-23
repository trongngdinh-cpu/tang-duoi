import numpy as np

def phan_phoi(z, nhiet=1.0, k=None, p=1.0):
    ra, tt = np.zeros(len(z)), np.argsort(-z, kind="stable")  #: Xếp token theo điểm giảm dần. `stable` để hòa điểm thì luôn cùng một thứ tự.
    if nhiet == 0:  #: Không chia cho 0 được, nên xử lý riêng: lấy luôn token cao nhất.
        ra[tt[0]] = 1
        return ra
    s = z[tt] / nhiet
    q = np.exp(s - s[0])  #: `s[0]` là điểm cao nhất vì đã xếp, trừ đi để khỏi tràn.
    if k:
        q[k:] = 0  #: Top-k.
    q /= q.sum()
    q[np.cumsum(q) - q >= p - 1e-12] = 0  #: Top-p: bỏ token nào mà tổng của các token **đứng trước** nó đã đủ `p`.
    if not q.any():  #: Luôn giữ ít nhất một token.
        q[0] = 1
    ra[tt] = q / q.sum()  #: Trả xác suất về đúng chỗ của token ban đầu.
    return ra
