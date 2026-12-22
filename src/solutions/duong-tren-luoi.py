def it_ton(luoi):
    f = [float("inf")] * len(luoi[0])
    f[0] = 0
    for hang in luoi:
        for j, x in enumerate(hang):
            f[j] = x + (min(f[j], f[j - 1]) if j else f[j])
    return f[-1]
