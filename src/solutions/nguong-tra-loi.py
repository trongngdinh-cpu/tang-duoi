def quyet(diem, san=0.3, cach=0.1):
    if not diem or diem[0] < san:  #: Kết quả tốt nhất vẫn thấp thì nói là không có, đừng cố trả lời.
        return "khong co"
    if len(diem) > 1 and diem[1] >= san and diem[0] - diem[1] < cach:  #: Hai kết quả ngang nhau thì câu hỏi có lẽ mơ hồ, hỏi lại.
        return "hoi lai"
    return "tra loi"
