import numpy as np

def nen(W, bit=8):
    if not 2 <= bit <= 8 or not np.isfinite(W).all():
        raise ValueError("bit từ 2 tới 8, W không được có nan hay inf")
    q = 2 ** (bit - 1) - 1
    s = np.abs(W).max(axis=1, keepdims=True) / q
    s = np.where(s == 0, 1, s)
    return np.clip(np.round(W / s), -q, q).astype(np.int8), s.astype(np.float32)
