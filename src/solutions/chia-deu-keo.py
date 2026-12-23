def chia_keo(keo, ban):
    moi_nguoi = keo // ban  #: `//` bỏ phần lẻ: 17 kẹo cho 5 người thì mỗi người 3 cái trọn vẹn.
    con_thua = keo % ban  #: `%` là phần dư: 17 trừ 15 cái đã chia, còn 2.
    return moi_nguoi, con_thua  #: Dấu phẩy gói hai giá trị lại làm một cặp. Người gọi nhận bằng `a, b = chia_keo(17, 5)`.
