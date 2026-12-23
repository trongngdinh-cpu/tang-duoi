def phuc_vu(yeu_cau, cho, lien_tuc):
    ngoi, ra, ke, t = {}, [None] * len(yeu_cau), 0, 0
    while ke < len(yeu_cau) or ngoi:
        if not ngoi and yeu_cau[ke][0] > t:
            t = yeu_cau[ke][0]
        if lien_tuc or not ngoi:  #: Kiểu cũ: phải đợi cả bàn đứng dậy mới cho khách mới vào. Kiểu mới: có ghế trống là vào ngay.
            while ke < len(yeu_cau) and len(ngoi) < cho and yeu_cau[ke][0] <= t:
                ngoi[ke] = yeu_cau[ke][1]
                ke += 1
        t += 1
        for i in list(ngoi):
            ngoi[i] -= 1
            if ngoi[i] == 0:
                ra[i] = t  #: Người xong trước được trả lời trước, không phải ngồi chờ người lâu nhất.
                del ngoi[i]
    return ra
