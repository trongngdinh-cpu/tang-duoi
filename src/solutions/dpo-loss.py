import numpy as np

def dpo(tot, xau, tot_goc, xau_goc, beta):
    x = beta * ((tot - tot_goc) - (xau - xau_goc))  #: Mức tăng của câu được chọn trừ mức tăng của câu bị loại.
    g = -beta * np.exp(-np.logaddexp(0, x)) / len(x)  #: Đạo hàm: $-\beta \, \sigma(-x)$, viết qua `logaddexp` để không tràn. Chia số mẫu vì loss là trung bình.
    return float(np.logaddexp(0, -x).mean()), g, -g, float((x > 0).mean())  #: Loss, gradient cho câu được chọn, gradient ngược dấu cho câu bị loại, và tỉ lệ cặp đang xếp đúng.
