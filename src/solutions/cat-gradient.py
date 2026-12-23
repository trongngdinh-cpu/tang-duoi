import numpy as np

def cat(gs, toi_da):
    n = float(np.sqrt(sum((g ** 2).sum() for g in gs)))  #: Độ dài của **mọi** gradient gộp lại, không cắt riêng từng cái.
    k = toi_da / n if n > toi_da else 1.0
    return [g * k for g in gs], n  #: Tất cả co theo cùng tỉ lệ: bước ngắn lại nhưng hướng không đổi.
