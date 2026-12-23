def saga(buoc, thu_bu=3):
    kq, xong = {}, []
    for ten, lam, bu in buoc:
        try:
            kq[ten] = lam(dict(kq))
        except BaseException as e:
            da_bu, ket = [], []
            for t, b in reversed(xong):
                for _ in range(thu_bu):
                    try:
                        b(kq[t])
                        da_bu.append(t)
                        break
                    except Exception:
                        pass
                else:
                    ket.append(t)
            if not isinstance(e, Exception):
                raise
            return "hoan tac", {"hong": ten, "loi": f"{type(e).__name__}: {e}", "da_bu": da_bu, "ket": ket}
        if bu:
            xong.append((ten, bu))
    return "ok", kq
