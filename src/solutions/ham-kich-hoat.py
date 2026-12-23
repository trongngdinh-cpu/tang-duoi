import numpy as np

def kich_hoat(ten, z):
    s = 1 / (1 + np.exp(-z))
    if ten == "sigmoid":
        return s, s * (1 - s)  #: Lớn nhất chỉ là 0.25. Đi ngược qua nhiều lớp sigmoid thì gradient teo dần.
    if ten == "tanh":
        t = np.tanh(z)
        return t, 1 - t * t
    if ten == "relu":
        return np.maximum(z, 0), (z > 0).astype(float)  #: ReLU: bên dương gradient giữ nguyên, bên âm bằng 0 hẳn.
    if ten == "leaky":
        return np.where(z > 0, z, 0.01 * z), np.where(z > 0, 1.0, 0.01)  #: Chừa một chút dốc bên âm để neuron không chết.
    return z * s, s + z * s * (1 - s)
