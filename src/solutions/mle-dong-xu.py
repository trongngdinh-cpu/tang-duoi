import math

def so(k, p):
    if k == 0:
        return 0.0
    return k * math.log(p) if p > 0 else -math.inf  #: Xác suất bằng 0 mà việc đó đã xảy ra thì tham số này không thể đúng.

def log_lik(p, ngua, sap):
    return so(ngua, p) + so(sap, 1 - p)  #: Lấy log để biến tích của rất nhiều số nhỏ thành tổng, không bị tụt về 0.
