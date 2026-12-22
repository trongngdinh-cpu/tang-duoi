import numpy as np

def khop_bac(x, y, bac):
    A = np.asarray(x, dtype=float)[:, None] ** np.arange(bac + 1)
    return np.linalg.lstsq(A, np.asarray(y, dtype=float), rcond=None)[0].tolist()
