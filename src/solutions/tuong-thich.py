def gay(cu, moi, chieu):
    S, D = (moi, cu) if chieu == "gui" else (cu, moi)
    loi = []
    for t in sorted(D):
        kieu, bat_buoc = D[t]
        if t in S and S[t][0] != kieu and (S[t][0], kieu) != ("int", "float"):
            loi.append((t, "đổi kiểu"))
        elif bat_buoc and t not in S:
            loi.append((t, "thiếu"))
        elif bat_buoc and not S[t][1]:
            loi.append((t, "có thể thiếu"))
    return loi


def an_toan(cu, moi):
    return not gay(cu, moi, "gui") and not gay(cu, moi, "doc")
