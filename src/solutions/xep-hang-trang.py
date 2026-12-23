def pagerank(lien_ket, d=0.85):
    n = len(lien_ket)
    diem = [1 / n] * n
    while True:
        cut = sum(x for x, ds in zip(diem, lien_ket) if not ds)  #: Trang không có liên kết nào: người đọc bị kẹt, nên chia đều điểm của nó cho mọi trang.
        moi = [(1 - d) / n + d * cut / n] * n  #: Có `1 - d` khả năng người đọc chán và nhảy tới một trang bất kỳ.
        for x, ds in zip(diem, lien_ket):
            for j in ds:
                moi[j] += d * x / len(ds)
        lech = sum(abs(a - b) for a, b in zip(moi, diem))
        diem = moi
        if lech < 1e-10:  #: Lặp tới khi điểm không đổi nữa. Đó chính là vector riêng ứng với trị riêng 1.
            return diem
