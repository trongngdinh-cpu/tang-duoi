def chon_lr(buoc, thap=1e-5, cao=1.0, n=60):
    tot = (float("inf"), thap)
    for i in range(n):
        lr = thap * (cao / thap) ** (i / (n - 1))  #: Tăng theo cấp số nhân, vì learning rate đáng thử trải dài từ 0.00001 tới 1.
        loss = buoc(lr)
        if not loss <= 4 * tot[0]:  #: Viết `not loss <= ...` để bắt được cả `nan`: mọi phép so với `nan` đều sai.
            return tot[1] / 10, i + 1  #: Lấy nhỏ hơn 10 lần so với chỗ loss thấp nhất, vì chỗ đó đã sát mép nổ.
        tot = min(tot, (loss, lr))
    return tot[1] / 10, n
