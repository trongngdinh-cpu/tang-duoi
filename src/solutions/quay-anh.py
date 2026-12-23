import numpy as np

def quay(diem, do):
    t = np.deg2rad(do)
    M = np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])  #: Cột thứ nhất là chỗ mà vector (1, 0) bay tới, cột thứ hai là chỗ của (0, 1).
    return np.asarray(diem) @ M.T  #: Mỗi điểm nằm ở một **hàng**, nên nhân bên phải với ma trận chuyển vị.
