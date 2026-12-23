from contextlib import contextmanager

def danh_gia(agent, viec, tao, lan=3):
    @contextmanager  #: Mỗi lần chạy có một môi trường mới, lần trước không để lại gì cho lần sau.
    def moi():
        m = tao()
        try:
            yield m
        finally:
            if hasattr(m, "dong"):
                m.dong()

    ra = {}
    for v in viec:
        with moi() as m:
            try:
                hong_de = bool(v["kiem"](m, None))  #: Chưa làm gì mà bài kiểm đã báo đạt thì **đề** bị hỏng.
            except Exception:
                hong_de = False
        if hong_de:
            ra[v["ten"]] = {"hong_de": True}
            continue
        dung, loi = [], []
        for hat in range(lan):
            with moi() as m:
                ben, ok = "agent", False
                try:
                    tl = agent(v["de"], m, hat)
                    ben = "kiem"  #: Đổi nhãn sang bên chấm, để biết lỗi nằm ở agent hay ở người ra đề.
                    ok = bool(v["kiem"](m, tl))
                except Exception as e:
                    loi.append((hat, ben, type(e).__name__))
            dung.append(ok)
        ra[v["ten"]] = {"dung": dung, "loi": loi}
    return ra
