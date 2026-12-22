def nen(ws):
    lon = max((abs(w) for w in ws), default=0)
    if lon == 0:
        return 1.0, [0] * len(ws), 0.0
    buoc = lon / 127
    q = [round(w / buoc) for w in ws]
    return buoc, q, max(abs(w - v * buoc) for w, v in zip(ws, q))
