import numpy as np

def mot_nong(nhan, k):
    return np.eye(k, dtype=int)[np.asarray(nhan)]
