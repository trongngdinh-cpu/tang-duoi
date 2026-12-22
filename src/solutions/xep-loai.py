def xep_loai(diem):
    if not 0 <= diem <= 10:
        return None
    if diem >= 8:
        return "giỏi"
    if diem >= 6.5:
        return "khá"
    if diem >= 5:
        return "đạt"
    return "học lại"
