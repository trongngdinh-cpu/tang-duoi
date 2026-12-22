def hoc(X, y, lr=1.0, luot=100):
    w, b = [0.0] * len(X[0]), 0.0
    for n in range(1, luot + 1):
        so_sai = 0
        for x, t in zip(X, y):
            sai = t - (sum(p * q for p, q in zip(w, x)) + b >= 0)
            if sai:
                so_sai += 1
                w = [p + lr * sai * q for p, q in zip(w, x)]
                b += lr * sai
        if so_sai == 0:
            return w, b, n, True
    return w, b, luot, False
