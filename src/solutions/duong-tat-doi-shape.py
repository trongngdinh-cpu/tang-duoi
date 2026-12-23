def duong_tat(vao, ra):
    if vao == ra:
        return None  #: Shape giống nhau thì cộng thẳng, không tốn tham số nào.
    for s in range(1, max(vao[1:]) + 1):
        if all(-(-a // s) == b for a, b in zip(vao[1:], ra[1:])):  #: `-(-a // s)` là chia làm tròn lên. Tìm bước nhảy đưa ảnh về đúng cỡ.
            return ra[0], s, vao[0] * ra[0]
    raise ValueError(f"không conv 1 × 1 nào đưa {vao} về {ra}")
