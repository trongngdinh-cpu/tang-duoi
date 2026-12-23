import numpy as np

def ridge(X, y, lam):
    mx, my = X.mean(axis=0), y.mean()
    Z = X - mx  #: Dời X về giữa để tách phần `b` ra, vì không nên phạt `b`.
    w = np.linalg.solve(Z.T @ Z + lam * np.eye(X.shape[1]), Z.T @ (y - my))  #: Cộng `lam` lên đường chéo: trọng số bị kéo nhỏ lại, và ma trận luôn giải được kể cả khi hai cột trùng nhau.
    return w, float(my - mx @ w)  #: Tính `b` sau cùng, sao cho đường thẳng đi qua điểm trung bình.
