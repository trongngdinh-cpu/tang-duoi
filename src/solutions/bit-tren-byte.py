from math import log

def so(van_ban, model):
    n = len(van_ban.encode()) * log(2)
    return sorted(((ten, round(loss(ma_hoa(van_ban)) / n, 3)) for ten, (ma_hoa, loss) in model.items()), key=lambda x: x[1])  #: Hai tokenizer cắt chữ khác nhau nên loss mỗi token không so được. Chia cho số **byte** của văn bản thì mẫu số giống nhau.
