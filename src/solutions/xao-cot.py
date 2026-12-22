import numpy as np

def quan_trong(predict, X, y, lan=10, hat=0):
    r, goc, ra = np.random.default_rng(hat), (predict(X) == y).mean(), []
    for j in range(X.shape[1]):
        diem = []
        for _ in range(lan):
            A = X.copy()
            A[:, j] = r.permutation(A[:, j])
            diem.append((predict(A) == y).mean())
        ra.append(goc - np.mean(diem))
    return np.array(ra)
