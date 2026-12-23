import numpy as np

def cd(x):
    return x / np.maximum(np.linalg.norm(x, axis=-1, keepdims=True), 1e-12)


class HaiVong:
    def __init__(self, X, m):
        self.m, self.to = m, cd(np.asarray(X, dtype=np.float32))  #: Giữ bản đủ chiều để chấm kỹ.
        self.nho = cd(np.asarray(X)[:, :m]).astype(np.float32)  #: Bản cắt ngắn, đã chuẩn hóa lại, để tìm nhanh.

    def tim(self, q, k, thu):
        s = self.nho @ cd(q[:self.m]).astype(np.float32)  #: Vòng một: so với cả kho bằng bản nhỏ.
        uv = np.argpartition(-s, thu - 1)[:thu] if thu < len(s) else np.arange(len(s))  #: Lấy `thu` ứng viên cao nhất. `argpartition` không xếp thứ tự nên nhanh hơn `argsort`.
        d = self.to[uv] @ cd(q)  #: Vòng hai: chấm lại các ứng viên bằng bản đủ chiều.
        return [(int(uv[i]), round(float(d[i]), 4)) for i in np.argsort(-d, kind="stable")[:k]]  #: Xếp theo điểm vòng hai.

    def trung(self, Q, k, thu):  #: Đo xem hai vòng ra giống cách so đủ chiều bao nhiêu phần.
        n = len(self.to)
        return round(float(np.mean([len({i for i, _ in self.tim(q, k, thu)} & {i for i, _ in self.tim(q, k, n)}) / k for q in Q])), 3)
