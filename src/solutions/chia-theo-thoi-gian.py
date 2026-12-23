def chia_tg(ngay, moc_val, moc_test):
    tt = sorted(range(len(ngay)), key=lambda i: ngay[i])  #: Xếp theo ngày rồi mới cắt. Chia ngẫu nhiên thì mô hình được học từ tương lai để đoán quá khứ.
    return ([i for i in tt if ngay[i] < moc_val],
            [i for i in tt if moc_val <= ngay[i] < moc_test],
            [i for i in tt if ngay[i] >= moc_test])
