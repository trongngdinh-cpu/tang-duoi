def lai(gia):
    tot, thap = 0, float("inf")
    for g in gia:
        thap = min(thap, g)  #: Giá thấp nhất **tính tới hôm nay**. Không được nhìn giá của những ngày sau.
        tot = max(tot, g - thap)  #: Nếu bán hôm nay thì lãi bao nhiêu. Khởi đầu bằng 0 nên giá chỉ giảm thì kết quả là không mua.
    return tot
