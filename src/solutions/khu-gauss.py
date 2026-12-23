def giai(A, b):
    M = [[float(x) for x in h] + [float(v)] for h, v in zip(A, b)]  #: Ghép vế phải vào cuối mỗi hàng, để mọi phép biến đổi áp lên cả hai vế cùng lúc.
    n, hang = len(A[0]), 0  #: Số ẩn, và số hàng đã xử lý xong.
    for c in range(n):
        tru = max(range(hang, len(M)), key=lambda i: abs(M[i][c]), default=None)  #: Chọn hàng có hệ số **lớn nhất** ở cột này làm trụ. Chia cho số quá nhỏ sẽ phóng to sai số.
        if tru is None or abs(M[tru][c]) < 1e-9:  #: Cột này toàn 0: ẩn này không có gì để khử.
            continue
        M[hang], M[tru] = M[tru], M[hang]  #: Đưa hàng trụ lên trên.
        k = M[hang][c]
        M[hang] = [x / k for x in M[hang]]  #: Chia cả hàng để hệ số của trụ thành 1.
        for i in range(len(M)):
            if i != hang:  #: Khử ở **mọi** hàng khác, cả trên lẫn dưới, nên cuối cùng khỏi phải thay ngược.
                k = M[i][c]
                M[i] = [x - k * y for x, y in zip(M[i], M[hang])]  #: Trừ đi một bội của hàng trụ.
        hang += 1  #: Thêm một hàng xong. Con số này lúc cuối chính là hạng.
    if any(all(abs(x) < 1e-9 for x in h[:-1]) and abs(h[-1]) > 1e-9 for h in M):  #: Hàng toàn 0 mà vế phải khác 0: 0 = 5, vô lý.
        return "không có"
    if hang < n:  #: Ít thông tin hơn số ẩn.
        return "vô số"
    return [h[-1] for h in M[:n]]  #: Vế trái đã thành ma trận đơn vị, vế phải chính là nghiệm.
