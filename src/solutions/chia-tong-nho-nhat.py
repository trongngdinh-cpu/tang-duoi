def chia_deu(viec, k):
    def so_gpu(t):  #: Nếu không GPU nào được làm quá `t`, thì cần bao nhiêu GPU?
        dem, dang = 1, 0
        for x in viec:
            if dang + x > t:
                dem, dang = dem + 1, 0
            dang += x
        return dem

    lo, hi = max(viec), sum(viec)
    while lo < hi:
        giua = (lo + hi) // 2
        if so_gpu(giua) <= k:  #: Đủ GPU thì thử mức trần thấp hơn. Cùng một khuôn với bài sức chở của tàu, chỉ khác câu chuyện.
            hi = giua
        else:
            lo = giua + 1
    return lo
