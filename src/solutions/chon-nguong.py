def nguong(diem, dung):
    can, tot = sum(map(bool, dung)), (None, 0.0)
    if not can:
        return tot
    for t in sorted(set(diem), reverse=True):  #: Chỉ cần thử các giá trị điểm có thật, vì ở giữa hai điểm thì kết quả không đổi.
        du_doan = [d for s, d in zip(diem, dung) if s >= t]
        f1 = 2 * sum(map(bool, du_doan)) / (len(du_doan) + can)  #: F1 viết gọn: hai lần số đúng chia cho số đã đưa ra cộng số cần tìm.
        if f1 > tot[1]:
            tot = (t, f1)
    return tot[0], round(tot[1], 3)
