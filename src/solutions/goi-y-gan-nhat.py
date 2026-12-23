import numpy as np

def gan_nhat(E, ten, tu, k):
    don = lambda v: v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-12)
    i = {t: j for j, t in enumerate(ten)}
    loai = (tu,) if isinstance(tu, str) else tu
    v = E[i[tu]] if isinstance(tu, str) else E[i[tu[0]]] - E[i[tu[1]]] + E[i[tu[2]]]  #: Phép loại suy: từ thứ hai cộng thêm khoảng cách từ `a` sang `c`.
    s = don(E) @ don(v)
    tt = [j for j in np.argsort(-s, kind="stable") if ten[j] not in loai]  #: Bỏ chính các từ trong câu hỏi, nếu không chúng luôn đứng đầu.
    return [(ten[j], round(float(s[j]), 3)) for j in tt[:k]]
