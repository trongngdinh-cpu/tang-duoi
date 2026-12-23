def dich(hoi_thoai, ma_hoa, db, sinh=False):
    ids, nhan = [], []
    for vai, chu in hoi_thoai:
        if vai not in ("system", "user", "assistant"):  #: Sai tên vai thì báo ngay, vì model sẽ không báo.
            raise ValueError(f"không có vai {vai}")
        than = [*ma_hoa(chu), db["het"]]  #: Nội dung cộng dấu kết thúc lượt.
        ids += [db[vai], *than]
        nhan += [-100, *(than if vai == "assistant" else [-100] * len(than))]  #: Dấu mở lượt không tính loss. Nội dung thì chỉ tính khi là lượt của assistant.
    if sinh:  #: Lúc dùng thật: mở sẵn lượt assistant để model biết tới phiên mình nói.
        ids.append(db["assistant"])
        nhan.append(-100)
    return ids, nhan
