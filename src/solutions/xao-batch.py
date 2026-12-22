import numpy as np

def cac_batch(n, co, hat):
    tt = np.random.default_rng(hat).permutation(n)
    for k in range(0, n, co):
        yield tt[k:k + co]
