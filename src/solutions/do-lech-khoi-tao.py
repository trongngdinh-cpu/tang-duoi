def do_lech(vao, ra, kieu):
    if isinstance(kieu, tuple):
        return do_lech(vao, ra, kieu[0]) / (2 * kieu[1]) ** 0.5  #: GPT-2 chia nhỏ thêm ở các lớp cộng vào đường tắt, vì cộng `2L` lần thì tổng to dần lên.
    bang = {"he": (2 / vao) ** 0.5, "xavier": (2 / (vao + ra)) ** 0.5, "lecun": (1 / vao) ** 0.5, "gpt2": 0.02}  #: `he` bù cho việc ReLU tắt mất một nửa, `xavier` cân cả lượt đi và lượt về.
    if kieu not in bang:
        raise ValueError(f"không có kiểu {kieu}")
    return bang[kieu]
