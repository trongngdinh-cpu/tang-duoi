import numpy as np

def cat(cau, nhung, pt=80, toi_da=10):
    n = len(cau)
    if n < 2:
        return [cau] if cau else []
    V = np.asarray(nhung(cau), float)

    def nhom(a, b):
        v = V[max(a, 0):b].mean(axis=0)
        return v / max(np.linalg.norm(v), 1e-12)

    kc = [1 - float(nhom(i - 1, i + 1) @ nhom(i + 1, i + 3)) for i in range(n - 1)]  #: So hai câu đứng trước với hai câu đứng sau. Lấy từng câu một thì quá nhiễu.
    nguong = np.percentile(kc, pt)  #: Chỉ cắt ở những chỗ đổi nghĩa mạnh nhất so với chính bài này.
    moc = [0] + [i + 1 for i, k in enumerate(kc) if k > nguong] + [n]

    def chia(a, b):
        if b - a <= toi_da:
            return [cau[a:b]]
        i = max(range(a, b - 1), key=lambda i: kc[i])  #: Đoạn vẫn quá dài thì cắt tiếp ở chỗ đổi nghĩa mạnh nhất bên trong.
        return chia(a, i + 1) + chia(i + 1, b)

    return [d for a, b in zip(moc, moc[1:]) for d in chia(a, b)]
