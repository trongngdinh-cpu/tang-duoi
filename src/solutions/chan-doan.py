def chan_doan(train, val, muc_tieu):
    benh = [(train - muc_tieu, "underfitting"), (val - train, "overfitting")]
    ra = [t for m, t in sorted(benh, key=lambda b: -b[0]) if m > 0.02] or ["ổn"]
    if val - train < -0.02:
        ra.append("kiểm tra rò rỉ")
    return ra
