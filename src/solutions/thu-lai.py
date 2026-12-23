def thu_lai(ham, lan, loai):
    for i in range(lan):
        try:
            return ham()  #: `return` nằm trong `try`: thành công là ra khỏi hàm luôn, không chạy vòng sau.
        except loai:  #: Chỉ thử lại với loại lỗi được chỉ định. Lỗi khác đi thẳng ra ngoài.
            if i == lan - 1:
                raise  #: `raise` không kèm gì là ném lại đúng lỗi vừa bắt, giữ nguyên dấu vết. Quên nó thì hàm im lặng trả về `None`.
