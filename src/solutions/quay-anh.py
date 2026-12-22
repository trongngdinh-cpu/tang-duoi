import numpy as np

def quay(diem, do):
    t = np.deg2rad(do)
    M = np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])
    return np.asarray(diem) @ M.T
