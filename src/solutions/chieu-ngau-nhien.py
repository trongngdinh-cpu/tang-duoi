import numpy as np

def chieu(X, k, hat=0):
    Z = X @ (np.random.default_rng(hat).normal(size=(X.shape[1], k)) / np.sqrt(k))  #: Nhân với một ma trận ngẫu nhiên, không học gì cả. Chia cho √k để độ dài trung bình không đổi.
    i, j = np.triu_indices(len(X), 1)
    kc = lambda A: np.linalg.norm(A[i] - A[j], axis=1)
    return Z, float(np.abs(kc(Z) / kc(X) - 1).max())  #: Cặp nào bị méo nhiều nhất. Số chiều cần giữ phụ thuộc vào số điểm, không phụ thuộc số chiều ban đầu.
