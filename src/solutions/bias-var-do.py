import numpy as np

def do(du_doan, that):
    tb = du_doan.mean(axis=0)  #: Trung bình các mô hình train trên các tập khác nhau.
    return float(((tb - that) ** 2).mean()), float(du_doan.var(axis=0).mean()), float(((du_doan - that) ** 2).mean())  #: Bias là trung bình đó lệch khỏi sự thật bao xa. Variance là các mô hình lệch nhau bao nhiêu. Cộng hai số lại đúng bằng sai số chung.
