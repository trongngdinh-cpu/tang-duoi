def cham(giong, tuoi, h=30, w=0.3, het_han=False):
    if het_han:
        return 0.0
    giam = 1 if h is None else 0.5 ** (max(tuoi, 0) / h)  #: Cứ `h` ngày thì độ mới còn một nửa. `None` là loại không bao giờ cũ, như định nghĩa.
    return round(float(giong * ((1 - w) + w * giam)), 4)  #: Độ mới chỉ chiếm một phần điểm, bài cũ mà đúng vẫn lên được.
