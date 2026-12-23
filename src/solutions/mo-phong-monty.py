import random

def ti_le_thang(n_cua, doi, lan, hat):
    r, thang = random.Random(hat), 0
    for _ in range(lan):
        xe, chon = r.randrange(n_cua), r.randrange(n_cua)
        con_lai = xe if xe != chon else r.choice([c for c in range(n_cua) if c != chon])  #: Người dẫn chương trình **biết** xe ở đâu nên không bao giờ mở trúng xe. Vì vậy nếu bạn chọn sai thì cửa còn lại chắc chắn là xe.
        thang += (con_lai if doi else chon) == xe
    return thang / lan  #: Chạy đủ nhiều thì tỉ lệ sẽ sát với xác suất thật.
