from itertools import groupby

def auc(diem, y):
    co = sum(y)
    khong = len(y) - co
    if not co or not khong:  #: Thiếu một lớp thì không có cặp nào để so.
        raise ValueError("cần có cả hai lớp")
    thang = duoi = 0  #: `duoi` là số mẫu "không" đã đi qua, tức có điểm thấp hơn.
    for _, nhom in groupby(sorted(zip(diem, y)), key=lambda c: c[0]):  #: Xếp theo điểm tăng dần rồi gom những mẫu **bằng điểm** lại một nhóm.
        nhan = [l for _, l in nhom]
        a, b = sum(nhan), len(nhan) - sum(nhan)  #: Trong nhóm này có mấy mẫu "có", mấy mẫu "không".
        thang += a * duoi + 0.5 * a * b  #: Mỗi mẫu "có" thắng mọi mẫu "không" đứng trước. Bằng điểm thì tính nửa.
        duoi += b
    return thang / (co * khong)  #: Chia cho tổng số cặp.
