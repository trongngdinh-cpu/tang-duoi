import numpy as np

def mat_na(dai, T):
    that = np.arange(T) < np.asarray(dai)[:, None]
    m = np.tril(np.ones((T, T), bool)) & that[:, None, :] & that[:, :, None]
    return m | (np.eye(T, dtype=bool) & ~that[:, :, None])
