from math import log

def kham(train, val, so_lop):
    if any(x != x for x in train + val) or train[-1] > 2 * train[0]:
        return "no"
    if train[0] > 2 * log(so_lop):
        return "khoi tao"
    if train[-1] > 0.95 * train[0]:
        return "khong hoc"
    if val[-1] > 1.1 * min(val) and train[-1] < train[-2]:
        return "overfit"
    if val[-1] == min(val):
        return "chua xong"
    return "on"
