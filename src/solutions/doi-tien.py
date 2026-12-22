def it_dong(dong, tien):
    f = [0] + [float("inf")] * tien
    for t in range(1, tien + 1):
        for d in dong:
            if d <= t and f[t - d] + 1 < f[t]:
                f[t] = f[t - d] + 1
    return f[tien] if f[tien] < float("inf") else -1
