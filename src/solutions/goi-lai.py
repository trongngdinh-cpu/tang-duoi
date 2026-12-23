def goi(gui, ngu, lan=4):
    for i in range(lan):
        status, headers, body = gui()
        nen_goi_lai = status == 429 or status >= 500  #: Chỉ gọi lại khi lỗi là tạm thời: bị giới hạn tốc độ, hoặc máy chủ hỏng. Lỗi 400 hay 404 thì gọi lại vẫn y vậy.
        if not nen_goi_lai or i == lan - 1:
            return status, body
        ngu(int(headers.get("Retry-After", 2 ** i)))  #: Máy chủ dặn chờ bao lâu thì nghe theo. Không dặn thì chờ gấp đôi sau mỗi lần.
