def saga(buoc, thu_bu=3):
    kq, xong = {}, []
    for ten, lam, bu in buoc:
        try:
            kq[ten] = lam(dict(kq))
        except BaseException as e:
            da_bu, ket = [], []
            for t, b in reversed(xong):  #: Hoàn tác **ngược** thứ tự: việc làm sau thì gỡ trước.
                for _ in range(thu_bu):
                    try:
                        b(kq[t])
                        da_bu.append(t)
                        break
                    except Exception:
                        pass
                else:  #: Thử nhiều lần vẫn không gỡ được thì ghi lại, để người thật xử lý.
                    ket.append(t)
            if not isinstance(e, Exception):
                raise  #: Người dùng bấm dừng chương trình thì gỡ xong vẫn phải để nó dừng.
            return "hoan tac", {"hong": ten, "loi": f"{type(e).__name__}: {e}", "da_bu": da_bu, "ket": ket}
        if bu:
            xong.append((ten, bu))
    return "ok", kq
