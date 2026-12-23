import numpy as np

def min_p(z, nguong, nhiet=1.0):
    s = z - z.max()
    s = np.where(np.exp(s) < nguong - 1e-12, -np.inf, s) / nhiet  #: `exp(s)` là tỉ lệ so với từ khả dĩ nhất. Từ nào dưới ngưỡng thì loại. Model đang chắc chắn thì còn ít từ, đang phân vân thì còn nhiều.
    e = np.exp(s)
    return e / e.sum()
