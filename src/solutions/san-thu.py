from contextlib import contextmanager

def danh_gia(agent, viec, tao, lan=3):
    @contextmanager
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
                hong_de = bool(v["kiem"](m, None))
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
                    ben = "kiem"
                    ok = bool(v["kiem"](m, tl))
                except Exception as e:
                    loi.append((hat, ben, type(e).__name__))
            dung.append(ok)
        ra[v["ten"]] = {"dung": dung, "loi": loi}
    return ra
