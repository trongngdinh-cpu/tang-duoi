import numpy as np

def p_value(a, b, lan=5000, hat=0):
    r, n = np.random.default_rng(hat), len(a)
    tat = np.array([*a, *b], dtype=float)
    lech = lambda x: abs(x[:n].mean() - x[n:].mean())
    that = lech(tat)
    dem = sum(lech(r.permutation(tat)) >= that - 1e-12 for _ in range(lan))
    return (dem + 1) / (lan + 1)
