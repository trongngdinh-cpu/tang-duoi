def pinball(that, du_doan, q):
    return sum(max(q * (t - d), (q - 1) * (t - d)) for t, d in zip(that, du_doan)) / len(that)  #: Đoán thấp bị phạt `q`, đoán cao bị phạt `1 - q`. Với q = 0.9, đoán thấp đau gấp 9 lần, nên mô hình tự đẩy con số lên cao.
