def chon_lr(buoc, thap=1e-5, cao=1.0, n=60):
    tot = (float("inf"), thap)
    for i in range(n):
        lr = thap * (cao / thap) ** (i / (n - 1))
        loss = buoc(lr)
        if not loss <= 4 * tot[0]:
            return tot[1] / 10, i + 1
        tot = min(tot, (loss, lr))
    return tot[1] / 10, n
