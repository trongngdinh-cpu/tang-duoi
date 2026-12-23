def do(hoi, rom, kim, dap, dai, vi_tri):
    kq = {}
    for n in dai:
        for v in vi_tri:
            cau = [rom[i % len(rom)] for i in range(n - 1)]
            cau.insert(round(v * (n - 1)), kim)  #: Đặt câu cần tìm vào đúng độ sâu muốn thử: đầu, giữa, cuối.
            kq[n, v] = dap.lower() in hoi(" ".join(cau)).lower()  #: Ra một bảng theo độ dài và vị trí. Nhiều model kém nhất ở khúc giữa.
    return kq
