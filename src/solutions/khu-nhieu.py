import numpy as np

def khu(X, k):
    tb = X.mean(axis=0)
    U, s, Vt = np.linalg.svd(X - tb, full_matrices=False)
    return U[:, :k] * s[:k] @ Vt[:k] + tb  #: Chỉ giữ k hướng mạnh nhất rồi dựng lại. Tín hiệu dồn vào vài hướng, còn nhiễu rải đều mọi hướng nên bị bỏ đi gần hết.
