def so_thieu(ds):
    n = len(ds)
    return n * (n + 1) // 2 - sum(ds)
