import numpy as np

def dbscan(X, eps, it_nhat):
    D = np.sqrt(((X[:, None] - X[None]) ** 2).sum(-1))
    gan = [np.flatnonzero(h <= eps) for h in D]
    nhan, c = [-1] * len(X), 0
    for i in range(len(X)):
        if nhan[i] != -1 or len(gan[i]) < it_nhat:  #: Điểm có quá ít hàng xóm thì không được mở cụm.
            continue
        nhan[i], chong = c, [i]
        while chong:
            u = chong.pop()
            if len(gan[u]) < it_nhat:  #: Điểm ở rìa được nhận vào cụm nhưng không kéo thêm ai.
                continue
            for v in gan[u]:
                if nhan[v] == -1:
                    nhan[v] = c  #: Điểm không ai kéo vào giữ nguyên -1, tức là nhiễu. K-means thì bắt mọi điểm phải thuộc một cụm.
                    chong.append(int(v))
        c += 1
    return nhan
