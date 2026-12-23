def dich(hoi_thoai, ma_hoa, db, sinh=False):
    ids, nhan = [], []
    for vai, chu in hoi_thoai:
        if vai not in ("system", "user", "assistant"):
            raise ValueError(f"không có vai {vai}")
        than = [*ma_hoa(chu), db["het"]]
        ids += [db[vai], *than]
        nhan += [-100, *(than if vai == "assistant" else [-100] * len(than))]
    if sinh:
        ids.append(db["assistant"])
        nhan.append(-100)
    return ids, nhan
