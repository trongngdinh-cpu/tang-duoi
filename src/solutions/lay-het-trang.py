def lay_het(gui, toi_da=100):
    con_tro = None
    for _ in range(toi_da):
        trang = gui(con_tro)
        yield from trang["items"]
        con_tro = trang["next"]
        if con_tro is None:
            return
