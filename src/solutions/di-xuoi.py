import numpy as np

HAM = {"relu": lambda z: np.maximum(z, 0), "tanh": np.tanh, "sigmoid": lambda z: 1 / (1 + np.exp(-np.clip(z, -500, 500)))}

def xuoi(x, lop, kich_hoat="relu"):
    if kich_hoat not in HAM:
        raise ValueError(f"không có hàm {kich_hoat}")
    ra = [x]
    for i, (W, b) in enumerate(lop):
        if ra[-1].shape[1] != W.shape[0]:
            raise ValueError(f"lớp {i}: đầu vào {ra[-1].shape} không khớp W {W.shape}")
        z = ra[-1] @ W + b
        ra.append(HAM[kich_hoat](z) if i < len(lop) - 1 else z)
    return ra
