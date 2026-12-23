def doc(manh):
    dem, ten, data = b"", "message", []
    for m in manh:
        dem += m
        while b"\n" in dem:
            dong, dem = dem.split(b"\n", 1)
            dong = dong.removesuffix(b"\r").decode()
            if not dong:
                if data:
                    yield ten, "\n".join(data)
                ten, data = "message", []
                continue
            truong, _, gia_tri = dong.partition(":")
            gia_tri = gia_tri.removeprefix(" ")
            if truong == "data":
                data.append(gia_tri)
            elif truong == "event":
                ten = gia_tri
    if data or dem:
        raise EOFError("kết nối đứt giữa một sự kiện")
