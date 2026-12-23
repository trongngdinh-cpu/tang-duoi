def doc(manh):
    dem, ten, data = b"", "message", []  #: Khay chứa byte chưa đủ dòng, tên sự kiện, và các dòng dữ liệu đã gom.
    for m in manh:
        dem += m
        while b"\n" in dem:  #: Trong khay còn dòng trọn vẹn thì xử lý tiếp.
            dong, dem = dem.split(b"\n", 1)  #: Lấy ra một dòng, phần còn lại để lại trong khay.
            dong = dong.removesuffix(b"\r").decode()  #: Giờ dòng đã trọn vẹn nên giải mã an toàn.
            if not dong:  #: Dòng trống: hết một sự kiện, đưa ra cho người dùng.
                if data:
                    yield ten, "\n".join(data)
                ten, data = "message", []
                continue
            truong, _, gia_tri = dong.partition(":")  #: Tách ở dấu hai chấm đầu tiên. Dòng ghi chú có tên trường rỗng nên tự bị bỏ qua.
            gia_tri = gia_tri.removeprefix(" ")
            if truong == "data":
                data.append(gia_tri)
            elif truong == "event":
                ten = gia_tri
    if data or dem:  #: Hết dữ liệu mà khay còn dở nghĩa là kết nối bị đứt, phải báo.
        raise EOFError("kết nối đứt giữa một sự kiện")
