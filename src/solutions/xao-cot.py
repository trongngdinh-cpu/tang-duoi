import numpy as np

def quan_trong(predict, X, y, lan=10, hat=0):
    r, goc, ra = np.random.default_rng(hat), (predict(X) == y).mean(), []
    for j in range(X.shape[1]):
        diem = []
        for _ in range(lan):
            A = X.copy()
            A[:, j] = r.permutation(A[:, j])  #: Xáo một cột: giá trị vẫn y như cũ nhưng không còn khớp với dòng nào.
            diem.append((predict(A) == y).mean())
        ra.append(goc - np.mean(diem))  #: Điểm tụt nhiều thì mô hình đang dựa nhiều vào cột đó. Không cần train lại.
    return np.array(ra)
