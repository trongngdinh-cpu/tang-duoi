def kiem_tra(ham):
    truong_hop = [
        ([3, 9, 4], 9),
        ([8, 2], 8),
        ([1, 5], 5),
        ([-5, -2, -9], -2),
        ([7], 7),
        ([], None),
    ]
    for ds, dung in truong_hop:
        ban_chep = list(ds)
        try:
            kq = ham(ds)
        except Exception:
            return False
        if kq != dung or ds != ban_chep:
            return False
    return True
