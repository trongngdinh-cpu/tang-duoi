def hoc(X, y, lr=1.0, luot=100):
    w, b = [0.0] * len(X[0]), 0.0  #: Mỗi đặc trưng một trọng số, bắt đầu bằng 0.
    for n in range(1, luot + 1):  #: Mỗi vòng là một epoch.
        so_sai = 0
        for x, t in zip(X, y):
            sai = t - (sum(p * q for p, q in zip(w, x)) + b >= 0)  #: Ra 1 (đoán thiếu), −1 (đoán thừa) hoặc 0 (đúng). Python coi `True` là 1.
            if sai:
                so_sai += 1
                w = [p + lr * sai * q for p, q in zip(w, x)]  #: Cộng một phần của `x` vào trọng số, theo chiều cần sửa.
                b += lr * sai  #: Độ lệch sửa như một trọng số có đầu vào luôn bằng 1.
        if so_sai == 0:  #: Đi trọn một lượt không sai mẫu nào: xong.
            return w, b, n, True
    return w, b, luot, False  #: Hết lượt mà vẫn còn sai, có thể dữ liệu không chia được bằng đường thẳng.
