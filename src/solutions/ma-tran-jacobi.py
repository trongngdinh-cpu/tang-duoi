import numpy as np

def jacobi_softmax(z):
    e = np.exp(z - np.max(z))
    p = e / e.sum()
    return np.diag(p) - np.outer(p, p)  #: Tăng một logit thì xác suất của chính nó lên, của mọi ô khác xuống. Mỗi hàng cộng lại bằng 0 vì tổng xác suất luôn là 1.
