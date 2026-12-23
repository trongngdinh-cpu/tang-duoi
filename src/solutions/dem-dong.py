def dem(ten):
    dong = tu = ky_tu = 0
    with open(ten, encoding="utf-8") as f:
        for d in f:  #: Đi từng dòng nên file 10 GB cũng chỉ giữ một dòng trong bộ nhớ. `f.read()` thì nạp cả file.
            dong += 1
            tu += len(d.split())  #: `split()` không đối số cắt theo mọi khoảng trắng, nhiều dấu cách liền nhau vẫn đúng.
            ky_tu += len(d)  #: `len(d)` tính cả ký tự xuống dòng ở cuối.
    return dong, tu, ky_tu
