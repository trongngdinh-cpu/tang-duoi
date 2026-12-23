def chan_doan(train, val, muc_tieu):
    benh = [(train - muc_tieu, "underfitting"), (val - train, "overfitting")]  #: Hai khoảng cách: train so với mục tiêu, và val so với train. Mỗi khoảng ứng với một bệnh.
    ra = [t for m, t in sorted(benh, key=lambda b: -b[0]) if m > 0.02] or ["ổn"]  #: Xếp bệnh nặng trước, chỉ giữ khoảng cách đủ lớn. Không có bệnh nào thì là ổn.
    if val - train < -0.02:  #: Val **tốt hơn** train một cách rõ rệt là chuyện lạ, thường là dữ liệu bị rò.
        ra.append("kiểm tra rò rỉ")
    return ra  #: Có thể mắc cả hai bệnh cùng lúc.
