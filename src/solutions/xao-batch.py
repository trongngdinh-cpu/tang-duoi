import numpy as np

def cac_batch(n, co, hat):
    tt = np.random.default_rng(hat).permutation(n)  #: Xáo lại mỗi epoch, nếu không mô hình sẽ học theo thứ tự của dữ liệu.
    for k in range(0, n, co):
        yield tt[k:k + co]  #: `yield` đưa ra từng batch. Batch cuối có thể ngắn hơn, vẫn phải dùng.
