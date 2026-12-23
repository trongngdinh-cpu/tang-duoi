def thu_tu(khoi, rong):
    ngang = sorted((k for k in khoi if k[2] - k[0] > 0.6 * rong), key=lambda k: k[1])  #: Khối rộng hơn 60% trang là tiêu đề hoặc bảng trải ngang, nó chia trang thành các phần.
    con = sorted((k for k in khoi if k[2] - k[0] <= 0.6 * rong), key=lambda k: k[0])

    def dai(ds):
        cot, phai = [], None
        for k in ds:
            if phai is None or k[0] >= phai:  #: Bắt đầu một cột mới khi khối nằm hẳn sang bên phải cột cũ.
                cot.append([])
                phai = k[2]
            cot[-1].append(k)
            phai = max(phai, k[2])
        return [k[4] for c in cot for k in sorted(c, key=lambda k: (k[1], k[0]))]  #: Đọc hết cột trái từ trên xuống, rồi mới sang cột phải.

    ra = []
    for n in ngang:
        ra += dai([k for k in con if k[1] < n[1]]) + [n[4]]
        con = [k for k in con if k[1] >= n[1]]
    return ra + dai(con)
