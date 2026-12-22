import numpy as np

def cat(gs, toi_da):
    n = float(np.sqrt(sum((g ** 2).sum() for g in gs)))
    k = toi_da / n if n > toi_da else 1.0
    return [g * k for g in gs], n
