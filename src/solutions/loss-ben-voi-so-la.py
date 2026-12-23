import numpy as np

def huber(y, du_doan, d):
    e = du_doan - y
    a = np.abs(e)
    return float(np.where(a <= d, e * e / 2, d * (a - d / 2)).mean()), np.clip(e, -d, d) / len(e)
