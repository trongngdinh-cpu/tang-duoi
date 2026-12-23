def agent(model, ham, nhiem_vu, max_buoc=10):
    tin = [nhiem_vu]
    for _ in range(max_buoc):
        b = model(tin)
        if b[0] == "noi":
            nhan = yield "xong", b[1]  #: `yield` đưa sự kiện ra ngoài rồi đứng chờ. Bên ngoài gửi gì vào thì hàm nhận lại ở đây.
            if not isinstance(nhan, str):
                return
            tin += [b[1], f"người dùng: {nhan}"]
            continue
        _, ten, doi_so = b
        chen = [(yield "goi", ten, doi_so)]
        if chen[0] is False:  #: Đã báo trước là sắp gọi, nên người dùng kịp ngăn lại **trước** khi chạy.
            kq = "người dùng từ chối"
        else:
            try:
                kq = str(ham[ten](**doi_so))
            except Exception as e:  #: Công cụ hỏng thì đưa lỗi cho model đọc, không làm chết vòng lặp.
                kq = f"lỗi: {e}"
        chen.append((yield "ket_qua", kq))
        tin += [f"gọi {ten}({doi_so!r})", kq] + [f"người dùng: {c}" for c in chen if isinstance(c, str)]
    yield ("het_buoc",)
