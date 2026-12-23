def lay_het(gui, toi_da=100):
    con_tro = None
    for _ in range(toi_da):  #: Có trần số trang. Máy chủ lỗi mà trả mãi cùng một con trỏ thì vẫn thoát ra được.
        trang = gui(con_tro)
        yield from trang["items"]  #: `yield from` đưa ra từng món của trang này. Người gọi lấy đủ thì dừng, các trang sau không bị tải.
        con_tro = trang["next"]
        if con_tro is None:
            return
