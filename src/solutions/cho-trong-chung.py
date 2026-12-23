def ranh_chung(lich, tu, toi, phut):
    luc = tu
    for a, b in sorted(k for ds in lich for k in ds):  #: Đổ lịch của mọi người vào một chỗ. Ai bận không quan trọng, chỉ cần biết lúc đó **có người** bận.
        if min(a, toi) - luc >= phut:  #: Khoảng trống từ `luc` tới cuộc họp kế tiếp có đủ dài không. `min(a, toi)` để không tính quá giờ làm việc.
            break
        luc = max(luc, b)  #: `max` vì cuộc họp này có thể đã kết thúc trước một cuộc dài hơn.
    return [luc, luc + phut] if luc + phut <= toi else None
