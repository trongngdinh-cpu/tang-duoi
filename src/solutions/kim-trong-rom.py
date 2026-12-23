def do(hoi, rom, kim, dap, dai, vi_tri):
    kq = {}
    for n in dai:
        for v in vi_tri:
            cau = [rom[i % len(rom)] for i in range(n - 1)]
            cau.insert(round(v * (n - 1)), kim)
            kq[n, v] = dap.lower() in hoi(" ".join(cau)).lower()
    return kq
