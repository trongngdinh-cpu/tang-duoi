import numpy as np

class IVF:
    def __init__(self, X, k, vong=10, hat=0):
        self.X = X
        C = X[np.random.default_rng(hat).choice(len(X), k, replace=False)].copy()  #: Tâm ban đầu là vài vector bốc ngẫu nhiên.
        for _ in range(vong):
            g = (X @ C.T).argmax(axis=1)  #: Mỗi vector thuộc vùng nào. Vector dài 1 nên dot product lớn nhất là gần nhất.
            for j in range(k):
                if (g == j).any():  #: Vùng rỗng thì giữ nguyên tâm cũ.
                    m = X[g == j].mean(axis=0)
                    C[j] = m / max(np.linalg.norm(m), 1e-12)  #: Tâm mới là trung bình, kéo về độ dài 1.
        g = (X @ C.T).argmax(axis=1)
        self.C, self.vung = C, [np.nonzero(g == j)[0] for j in range(k)]  #: Lưu tâm và danh sách thành viên của từng vùng.

    def tim(self, q, top, p):
        ids = np.sort(np.concatenate([self.vung[j] for j in np.argsort(-(self.C @ q))[:p]]))  #: Gom thành viên của `p` vùng gần nhất. Xếp lại để hòa điểm thì số nhỏ đứng trước, giống cách so hết.
        return ids[np.argsort(-(self.X[ids] @ q), kind="stable")[:top]], len(ids)  #: So kỹ trong nhóm đó, trả thêm số vector đã phải so.
