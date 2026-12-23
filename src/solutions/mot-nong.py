import numpy as np

def mot_nong(nhan, k):
    return np.eye(k, dtype=int)[np.asarray(nhan)]  #: `np.eye(k)` có hàng thứ `i` toàn 0 trừ ô `i`. Lấy theo nhãn là ra luôn, không cần vòng lặp.
