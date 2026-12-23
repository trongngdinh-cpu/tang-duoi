def chon(lich_su, toi_thieu=3, giu=5):
    diem, chua = {}, []
    for t in sorted(set().union(*(b for b, _ in lich_su))):
        co = [bool(x) for b, x in lich_su if t in b]  #: So những lần có dùng bài học này với những lần không dùng.
        khong = [bool(x) for b, x in lich_su if t not in b]
        if min(len(co), len(khong)) < toi_thieu:  #: Quá ít lần thử thì để riêng ra, chưa kết luận.
            chua.append(t)
        else:
            diem[t] = sum(co) / len(co) - sum(khong) / len(khong)  #: Chênh lệch tỉ lệ thành công. Âm nghĩa là bài học này làm hại.
    tot = sorted((t for t in diem if diem[t] > 0), key=lambda t: (-diem[t], t))[:giu]
    return [(t, round(diem[t], 3)) for t in tot], [t for t in diem if t not in tot], chua
