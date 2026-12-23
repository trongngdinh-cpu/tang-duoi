def _tinh(D, loai, nghi, khach):
    Q, R, X = dict.fromkeys(D, 0.0), {}, 0.0
    for n in range(1, khach + 1):
        R = {k: d * (1 + Q[k]) if loai[k] == "hang" else d for k, d in D.items()}  #: Tới một trạm thì phải chờ những người đang xếp hàng ở đó, rồi mới tới lượt mình.
        X = n / (nghi + sum(R.values()))  #: Mỗi người đi một vòng hết bao lâu thì suy ra mỗi giây phục vụ được bao nhiêu lượt.
        Q = {k: X * r for k, r in R.items()}
    return X, R


def mva(tram, nghi, khach):
    D, loai = {k: v[0] * v[1] for k, v in tram.items()}, {k: v[2] for k, v in tram.items()}
    X, R = _tinh(D, loai, nghi, khach)
    hang = sorted(k for k in D if loai[k] == "hang")
    nghen = max(hang, key=D.get) if hang else None  #: Trạm tốn nhiều thời gian nhất cho mỗi lượt là chỗ nghẽn.
    d = D[nghen] if nghen is not None else 0
    return {"luot_giay": round(X, 4), "cho": round(sum(R.values()), 4), "ban": {k: round(X * D[k], 4) for k in D if loai[k] == "hang"},
            "nghen": nghen, "tran": round(1 / d, 4) if d else None, "vua": round((nghi + sum(D.values())) / d, 4) if d else None}


def neu_nhanh_hon(tram, nghi, khach, ten, lan):
    D, loai = {k: v[0] * v[1] for k, v in tram.items()}, {k: v[2] for k, v in tram.items()}
    cu, _ = _tinh(D, loai, nghi, khach)
    moi, _ = _tinh(D | {ten: D[ten] / lan}, loai, nghi, khach)  #: Thử làm nhanh một trạm rồi tính lại. Nhanh gấp đôi ở chỗ không nghẽn thì gần như không được gì.
    return round(moi / cu, 3)
