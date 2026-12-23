def so_thieu(ds):
    n = len(ds)
    return n * (n + 1) // 2 - sum(ds)  #: Tổng đáng lẽ phải có trừ đi tổng đang có. Chỉ đi qua list một lần và không cần sổ ghi gì.
