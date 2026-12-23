def phuc_vu(yeu_cau, cho, lien_tuc):
    ngoi, ra, ke, t = {}, [None] * len(yeu_cau), 0, 0
    while ke < len(yeu_cau) or ngoi:
        if not ngoi and yeu_cau[ke][0] > t:
            t = yeu_cau[ke][0]
        if lien_tuc or not ngoi:
            while ke < len(yeu_cau) and len(ngoi) < cho and yeu_cau[ke][0] <= t:
                ngoi[ke] = yeu_cau[ke][1]
                ke += 1
        t += 1
        for i in list(ngoi):
            ngoi[i] -= 1
            if ngoi[i] == 0:
                ra[i] = t
                del ngoi[i]
    return ra
