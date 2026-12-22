import numpy as np

def nen(anh, bang_mau):
    a, b = anh.astype(float), bang_mau.astype(float)
    i = ((a[:, :, None] - b) ** 2).sum(-1).argmin(-1)
    return i, bang_mau[i]
