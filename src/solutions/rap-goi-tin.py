def rap(goi):
    can, cho = 0, {}
    for so, noi_dung in goi:
        if so >= can:
            cho[so] = noi_dung
        while can in cho:
            yield cho.pop(can)
            can += 1
