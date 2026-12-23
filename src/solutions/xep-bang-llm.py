def xep(ds, llm, rong=20, buoc=10):
    if not 0 < buoc <= rong:
        raise ValueError("cần 0 < buoc <= rong")
    ds = list(ds)
    if len(ds) < 2:
        return ds
    a = max(0, len(ds) - rong)
    while True:
        w = ds[a:a + rong]
        try:
            tl = llm(list(w))
        except Exception:
            tl = None
        if isinstance(tl, list):
            hop = [i - 1 for i in dict.fromkeys(tl) if isinstance(i, int) and 1 <= i <= len(w)]
            ds[a:a + rong] = [w[i] for i in hop] + [x for i, x in enumerate(w) if i not in hop]
        if a == 0:
            return ds
        a = max(0, a - buoc)
