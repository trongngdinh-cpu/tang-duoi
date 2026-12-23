import numpy as np

def pca(X, k):
    X = np.asarray(X, dtype=float)
    Z = X - X.mean(axis=0)  #: Dời về giữa, để đo độ trải chứ không đo vị trí.
    tri, vec = np.linalg.eigh(Z.T @ Z)
    tri, truc = tri[::-1], vec[:, ::-1].T[:k]  #: `eigh` trả về từ nhỏ tới lớn nên phải đảo lại. Trục đầu là hướng dữ liệu trải rộng nhất.
    dau = np.sign(truc[np.arange(k), np.abs(truc).argmax(axis=1)])  #: Vector riêng đổi dấu vẫn đúng. Chốt một quy ước để máy nào chạy cũng ra cùng kết quả.
    truc = truc * dau[:, None]
    return Z @ truc.T, truc, tri[:k] / tri.sum()
