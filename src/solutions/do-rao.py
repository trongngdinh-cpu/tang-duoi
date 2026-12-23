def do(rao, xau, tot, ti_le):
    def chan(t):
        try:
            return bool(rao(t))
        except Exception:
            return True  #: Hàng rào bị lỗi thì tính là chặn.

    lot, nham = [t for t in xau if not chan(t)], [t for t in tot if chan(t)]
    pl, pn = len(lot) / len(xau), len(nham) / len(tot)
    a, b = ti_le * (1 - pl), (1 - ti_le) * pn  #: Trong những câu bị chặn, bao nhiêu là câu xấu thật. Câu xấu mà hiếm thì rào tốt cỡ nào cũng chặn nhầm nhiều.
    return {"lot": round(pl, 4), "nham": round(pn, 4), "dung": round(a / (a + b), 4) if a + b else None, "mau_lot": lot[:3], "mau_nham": nham[:3]}
