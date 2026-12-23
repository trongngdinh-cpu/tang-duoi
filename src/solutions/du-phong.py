def du_phong(khoi, bat=(Exception,), kiem=None):
    def goi(x):
        nhat_ky, cuoi = [], None
        for f in khoi:
            try:
                kq = f(x)
            except tuple(bat) as e:
                cuoi = e
                nhat_ky.append(f"{f.__name__}: {type(e).__name__}")
                continue
            if kiem is None or kiem(kq):
                return kq
            nhat_ky.append(f"{f.__name__}: không đạt")
        raise RuntimeError("; ".join(nhat_ky)) from cuoi
    return goi
