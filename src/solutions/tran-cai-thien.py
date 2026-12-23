from collections import Counter

def uu_tien(loi, tong, cong):
    ra = []
    for loai, so in Counter(loi).items():
        if loai in cong:
            diem = so / tong * 100  #: Sửa hết loại lỗi này thì được thêm **tối đa** bấy nhiêu điểm.
            ra.append((loai, diem, diem / cong[loai]))  #: Chia cho công sức, để việc dễ mà lợi nhiều lên đầu.
    return sorted(ra, key=lambda r: (-r[2], r[0]))
