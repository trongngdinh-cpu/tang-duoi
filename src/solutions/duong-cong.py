import numpy as np

def khop_bac(x, y, bac):
    A = np.asarray(x, dtype=float)[:, None] ** np.arange(bac + 1)  #: Mỗi cột là một lũy thừa của x. Với mô hình thì đây vẫn là linear regression, chỉ là có thêm đặc trưng.
    return np.linalg.lstsq(A, np.asarray(y, dtype=float), rcond=None)[0].tolist()
