import random
from collections import Counter

def chia(nhom, ti_le, hat=0):
    dem = Counter(nhom)  #: Mỗi nhóm có bao nhiêu dòng.
    if len(dem) < 2:  #: Một nhóm thì không cách nào chia mà không rò.
        raise ValueError("cần ít nhất hai nhóm để chia")
    ten = sorted(dem)  #: Xếp trước rồi mới xáo, để cùng hạt giống thì luôn ra cùng kết quả.
    random.Random(hat).shuffle(ten)
    test, so = set(), 0
    for t in ten[:-1]:  #: Chừa lại nhóm cuối, để phần train không bao giờ rỗng.
        if so >= ti_le * len(nhom):  #: Đủ số dòng cho phần test thì dừng.
            break
        test.add(t)  #: Cả nhóm vào test, không cắt đôi.
        so += dem[t]
    return [i for i, g in enumerate(nhom) if g not in test], [i for i, g in enumerate(nhom) if g in test]  #: Trả về **vị trí** các dòng, người gọi tự lấy dữ liệu.
