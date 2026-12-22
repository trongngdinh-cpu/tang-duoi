def dem(ten):
    dong = tu = ky_tu = 0
    with open(ten, encoding="utf-8") as f:
        for d in f:
            dong += 1
            tu += len(d.split())
            ky_tu += len(d)
    return dong, tu, ky_tu
