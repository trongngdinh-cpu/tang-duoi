def goi(gui, ngu, lan=4):
    for i in range(lan):
        status, headers, body = gui()
        nen_goi_lai = status == 429 or status >= 500
        if not nen_goi_lai or i == lan - 1:
            return status, body
        ngu(int(headers.get("Retry-After", 2 ** i)))
