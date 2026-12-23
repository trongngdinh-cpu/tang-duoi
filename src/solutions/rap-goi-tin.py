def rap(goi):
    can, cho = 0, {}  #: Đang cần gói số mấy, và những gói tới sớm đang nằm chờ.
    for so, noi_dung in goi:  #: Gói tới theo thứ tự bất kỳ.
        if so >= can:  #: Gói cũ hơn là bản gửi trùng, bỏ qua.
            cho[so] = noi_dung  #: Cất theo số thứ tự. Tới trùng thì chỉ ghi đè.
        while can in cho:  #: Có đúng gói đang cần thì giao, và biết đâu các gói sau nó cũng đã tới rồi.
            yield cho.pop(can)  #: Giao ngay, không đợi hết. `pop` lấy ra và xóa luôn cho đỡ tốn bộ nhớ.
            can += 1  #: Chờ số tiếp theo.
