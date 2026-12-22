def do_lech(vao, ra, kieu):
    if isinstance(kieu, tuple):
        return do_lech(vao, ra, kieu[0]) / (2 * kieu[1]) ** 0.5
    bang = {"he": (2 / vao) ** 0.5, "xavier": (2 / (vao + ra)) ** 0.5, "lecun": (1 / vao) ** 0.5, "gpt2": 0.02}
    if kieu not in bang:
        raise ValueError(f"không có kiểu {kieu}")
    return bang[kieu]
