import numpy as np

def kernel_perceptron(X, y, gamma, luot=20):
    K = lambda A, B: np.exp(-gamma * ((A[:, None] - B[None]) ** 2).sum(axis=-1))  #: Hai điểm càng gần thì con số càng sát 1.
    G, a = K(X, X), np.zeros(len(X))
    for _ in range(luot):
        sai = 0
        for i in range(len(X)):
            if y[i] * ((a * y) @ G[i]) <= 0:  #: Đoán bằng cách hỏi mọi điểm đã từng bị sai, ai giống hơn thì nói to hơn. Không có `w`, chỉ có các điểm.
                a[i] += 1  #: Đoán sai điểm nào thì điểm đó được thêm một phiếu.
                sai += 1
        if not sai:
            break
    return lambda Q: np.where(K(Q, X) @ (a * y) >= 0, 1, -1)
