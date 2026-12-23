import zlib

import numpy as np

def bo_trung(van_ban, nguong=0.8, so_ham=128, hat=0):
    r, p = np.random.default_rng(hat), np.uint64(4294967311)
    a, b = (r.integers(1, 2 ** 31, so_ham, dtype=np.uint64) for _ in range(2))
    giu, ky = [], np.empty((len(van_ban), so_ham), np.uint64)
    for i, v in enumerate(van_ban):
        t = v.split()
        cum = {" ".join(t[k:k + 3]) for k in range(max(1, len(t) - 2))}  #: Cắt văn bản thành các cụm ba từ, hai bài gần giống nhau thì chung nhiều cụm.
        x = np.array([zlib.crc32(c.encode()) for c in cum], np.uint64)
        s = ((x[:, None] * a + b) % p).min(axis=0)  #: Với mỗi hàm băm, chỉ giữ số nhỏ nhất. Xác suất hai bài có cùng số nhỏ nhất đúng bằng tỉ lệ cụm chung.
        n = len(giu)
        if n == 0 or (ky[:n] == s).mean(axis=1).max() < nguong:  #: So 128 con số thay vì so cả bài. Giống quá ngưỡng thì bỏ.
            ky[n] = s
            giu.append(i)
    return giu
