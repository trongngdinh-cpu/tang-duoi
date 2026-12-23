import math

def log(p):
    return math.log(p) if p > 0 else -math.inf  #: Xác suất 0 thì log là âm vô cực, không phải lỗi.

def cap_nhat(prior, likelihood, bang_chung):
    diem = {g: log(p) + sum(log(likelihood[g][q]) for q in bang_chung) for g, p in prior.items()}  #: Với mỗi giả thuyết: log của prior cộng log của từng bằng chứng.
    cao = max(diem.values())  #: Để trừ đi cho khỏi tràn số.
    if cao == -math.inf:  #: Mọi giả thuyết đều bị loại: bằng chứng mâu thuẫn với tất cả.
        raise ValueError("bằng chứng loại hết mọi giả thuyết")
    e = {g: math.exp(s - cao) for g, s in diem.items()}  #: Đưa về thang thường, còn lệch nhau một hệ số chung.
    tong = sum(e.values())
    return {g: v / tong for g, v in e.items()}  #: Chia cho tổng thì hệ số chung biến mất.
