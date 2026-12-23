import numpy as np

def dong_goi(tai_lieu, T, het=0):
    dong = np.array([t for d in tai_lieu for t in (*d, het)], int)
    X = dong[:len(dong) // T * T].reshape(-1, T)
    so = np.cumsum(X == het, axis=1) - (X == het)
    nhin = (so[:, :, None] == so[:, None, :]) & np.tril(np.ones((T, T), bool))
    return X, nhin.sum(axis=-1) - 1, nhin
