import numpy as np

def tri_rieng_cua(A, v):
    A, v = np.asarray(A, dtype=float), np.asarray(v, dtype=float)
    if not v.any():
        return None
    w = A @ v
    k = (v @ w) / (v @ v)  #: Nếu v chỉ bị kéo dài thì đây là số lần kéo.
    return float(k) if np.allclose(w, k * v, atol=1e-9) else None  #: Thử lại: nhân k vào v có ra đúng `w` không. Hướng bị đổi thì không phải vector riêng.
