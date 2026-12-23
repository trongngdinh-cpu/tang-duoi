def tong_chan(ds):
    tong = 0  #: Chỗ gom kết quả, đặt **trước** vòng lặp. Đặt bên trong thì mỗi lượt lại về 0.
    for x in ds:  #: Đi qua từng số. List rỗng thì không có lượt nào, `tong` vẫn là 0, và đó đúng là đáp án.
        if x % 2 == 0:  #: Chia 2 dư 0 là số chẵn. Đúng với cả số âm và số 0.
            tong += x  #: Viết gọn của `tong = tong + x`.
    return tong  #: Thụt lề ngang với `for`, nên chỉ trả về khi đã đi hết. Thụt vào trong `for` thì hàm thoát ngay ở lượt đầu. Đây là bug hay gặp nhất của bài này.
