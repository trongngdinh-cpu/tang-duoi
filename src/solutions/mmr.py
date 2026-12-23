import numpy as np

def mmr(q, D, k, lam=0.5):
    s, gan, chon, da = D @ q, np.full(len(D), -np.inf), [], np.zeros(len(D), bool)
    for _ in range(min(k, len(D))):
        phat = gan if chon else np.zeros(len(D))
        i = int(np.argmax(np.where(da, -np.inf, lam * s - (1 - lam) * phat)))  #: Điểm liên quan trừ đi độ giống với đoạn gần nhất đã chọn.
        chon.append(i)
        da[i] = True
        gan = np.maximum(gan, D @ D[i])  #: Chỉ cập nhật với đoạn vừa chọn thêm, không so lại từ đầu.
    return chon
