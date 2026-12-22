import numpy as np

def huber(y, doan, d):
    e = doan - y
    a = np.abs(e)
    return float(np.where(a <= d, e * e / 2, d * (a - d / 2)).mean()), np.clip(e, -d, d) / len(e)
