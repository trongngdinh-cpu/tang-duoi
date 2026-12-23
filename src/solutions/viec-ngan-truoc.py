def cho_trung_binh(viec):
    if not viec:
        return 0
    gio = cho = 0
    for t in sorted(viec):  #: Việc ngắn lên trước thì ít người phải chờ lâu. Đây là cách sắp cho thời gian chờ trung bình nhỏ nhất.
        cho += gio  #: Việc này đã chờ đúng bằng tổng thời gian các việc đứng trước.
        gio += t
    return cho / len(viec)
