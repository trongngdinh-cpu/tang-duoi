def cai_thien(lam, cham, rut, max_lan=5, dat=1.0, kien_nhan=2):
    bai_hoc, tot, te = [], None, 0  #: Sổ tay, bản tốt nhất kèm điểm, và số lần liền không khá hơn.
    for lan in range(1, max_lan + 1):
        ban = lam(list(bai_hoc))  #: Làm bài, có đọc sổ tay trước.
        diem, nhan_xet = cham(ban)
        if tot is None or diem > tot[1]:  #: Giữ bản **tốt nhất**, không phải bản mới nhất.
            tot, te = (ban, diem), 0
        else:
            te += 1
        ly_do = "dat" if diem >= dat else "khong kha hon" if te >= kien_nhan else "het lan" if lan == max_lan else None  #: Ba lý do dừng, xét theo thứ tự: đạt, không khá hơn, hết lần.
        if ly_do:
            return {"ban": tot[0], "diem": tot[1], "bai_hoc": bai_hoc, "lan": lan, "ly_do": ly_do}
        bai = rut(ban, nhan_xet)  #: Rút một bài học từ bản vừa làm.
        if bai is not None and bai not in bai_hoc:  #: Không ghi trùng, để sổ không phình ra.
            bai_hoc.append(bai)
