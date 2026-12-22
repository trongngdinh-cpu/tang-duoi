import numpy as np

def xuong_doc(grad, w, lr, buoc=1000, dung=1e-8):
    for k in range(buoc):
        g = grad(w)
        if np.linalg.norm(g) < dung:
            return w, k
        w = w - lr * g
        if not np.isfinite(w).all():
            raise OverflowError(f"nổ sau {k + 1} bước, hãy giảm learning rate")
    return w, buoc
