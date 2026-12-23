def di(cau, buoc, tim, doc, max_chang=4):
    chang, doan, da_hoi, lap = [], [], set(), 0

    def ra(tra_loi, ly_do):
        return {"tra_loi": tra_loi, "ly_do": ly_do, "chang": chang, "doan": doan}

    while True:
        loai, x = buoc(cau, list(chang))  #: Mỗi chặng nhìn lại những gì đã biết rồi mới quyết định hỏi gì tiếp.
        if loai == "xong":
            return ra(x, "xong")
        if len(chang) >= max_chang:
            return ra(None, "het chang")
        khoa = " ".join(x.lower().split())
        if khoa in da_hoi:  #: Hỏi lại đúng câu cũ thì nhắc cho model biết. Lần thứ hai liên tiếp thì dừng.
            chang.append((x, "đã hỏi rồi"))
            lap += 1
            if lap == 2:
                return ra(None, "lap")
            continue
        lap = 0
        da_hoi.add(khoa)
        ds = tim(x)
        dap = doc(x, ds)
        if dap is not None:
            doan += [d for d in ds if d not in doan]
        chang.append((x, "không tìm thấy" if dap is None else dap))  #: Không tìm thấy cũng phải ghi lại, để model đổi hướng.
