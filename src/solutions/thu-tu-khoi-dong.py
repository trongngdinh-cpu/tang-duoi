def khoi_dong(dv, gioi_han=120):
    nho, dang = {}, set()

    def thoa(ten, dieu_kien):
        tt, t = bat(ten)
        if tt != "chay":
            return None
        s = dv[ten]
        if dieu_kien == "khoe":  #: "Đã chạy" khác với "đã sẵn sàng". Database mở máy xong vẫn cần vài giây mới nhận kết nối.
            k = s.get("khoe_sau", 0)
            t = None if k is None else t + k
        elif dieu_kien == "xong":
            t = None if "xong_sau" not in s or s.get("ma", 0) else t + s["xong_sau"]  #: Chờ một việc chạy xong, và phải xong với mã 0.
        return t if t is not None and t <= gioi_han else None

    def bat(ten):
        if ten in nho:
            return nho[ten]
        if ten not in dv or ten in dang:
            raise ValueError(f"phụ thuộc hỏng ở {ten}")
        dang.add(ten)
        moc = [(k, thoa(k, d)) for k, d in dv[ten].get("can", {}).items()]
        dang.discard(ten)
        hong = next((k for k, t in moc if t is None), None)
        nho[ten] = ("khong chay", hong) if hong else ("chay", max((t for _, t in moc), default=0))  #: Bắt đầu được khi thứ chậm nhất trong các thứ nó cần đã xong.
        return nho[ten]

    return {ten: bat(ten) for ten in dv}
