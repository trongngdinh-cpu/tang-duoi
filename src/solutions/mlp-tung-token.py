import numpy as np

def doc_lap(f, x):
    return bool(np.allclose(np.concatenate([f(x[i:i + 1]) for i in range(len(x))]), f(x), atol=1e-9))  #: Chạy từng token một và chạy cả câu phải ra y hệt. Khác nhau nghĩa là các token đã trao đổi với nhau.
