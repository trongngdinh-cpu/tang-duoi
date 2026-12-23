import numpy as np

def huber(y, du_doan, d):
    e = du_doan - y
    a = np.abs(e)
    return float(np.where(a <= d, e * e / 2, d * (a - d / 2)).mean()), np.clip(e, -d, d) / len(e)  #: Sai ít thì phạt theo bình phương, sai nhiều thì chỉ phạt theo đường thẳng. Gradient bị chặn ở ± d, nên một điểm lạ không kéo lệch cả mô hình.
