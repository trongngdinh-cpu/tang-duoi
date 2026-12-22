import numpy as np

def tri_rieng_cua(A, v):
    A, v = np.asarray(A, dtype=float), np.asarray(v, dtype=float)
    if not v.any():
        return None
    w = A @ v
    k = (v @ w) / (v @ v)
    return float(k) if np.allclose(w, k * v, atol=1e-9) else None
