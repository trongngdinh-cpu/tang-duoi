def uoc(o, dich, cheo):
    doc, ngang = abs(o[0] - dich[0]), abs(o[1] - dich[1])  #: Lệch bao nhiêu hàng và bao nhiêu cột.
    return max(doc, ngang) if cheo else doc + ngang  #: Bước chéo sửa cả hai độ lệch cùng lúc nên lấy số lớn. Bước thẳng chỉ sửa được một nên phải cộng.
