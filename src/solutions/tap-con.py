def tap_con(ds):
    ra, dang = [], []

    def thu(i):
        if i == len(ds):  #: Đã quyết định xong cho mọi phần tử.
            ra.append(dang[:])  #: Cất bản sao.
            return
        dang.append(ds[i])  #: Nhánh thứ nhất: **lấy** phần tử này.
        thu(i + 1)
        dang.pop()  #: Trả lại như cũ.
        thu(i + 1)  #: Nhánh thứ hai: **không lấy**. Mỗi phần tử có hai lựa chọn nên có 2ⁿ tập con.

    thu(0)
    return ra
