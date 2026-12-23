def doc(so_lieu, moc, muc_tieu=0.995, nguong=3):
    n, cho_hong = len(so_lieu), 1 - muc_tieu  #: Mỗi phút được phép hỏng bao nhiêu phần.
    xau = [t > 0 and h / t > nguong * cho_hong for _, t, h in so_lieu]  #: Phút nào hỏng gấp mấy lần mức cho phép thì là phút xấu.
    i = next((i for i in range(n - 2) if all(xau[i:i + 3])), None)  #: Sự cố bắt đầu khi có ba phút xấu **liền nhau**, để một cú nhích không tính.
    if i is None:
        return None
    j = next((j for j in range(i, n - 4) if not any(xau[j:j + 5])), None)  #: Kết thúc khi yên đủ năm phút liền.
    dau = so_lieu[i][0]
    cb, gn = moc.get("canh_bao"), moc.get("giam_nhe")
    hong = sum(h for _, _, h in so_lieu[i:j])  #: Tổng số lượt hỏng trong lúc đó.
    nghi = max((p for p in moc.get("phat_hanh", []) if dau - 30 <= p <= dau), default=None)  #: Lần phát hành gần nhất trong 30 phút trước đó là nghi phạm số một.
    biet = None if cb is None else max(0, cb - dau)  #: Từ lúc hỏng tới lúc có cảnh báo. Không có cảnh báo thì là không biết.
    khuyen = []
    if biet is None or biet > 5:
        khuyen.append("thêm cảnh báo")
    if gn is None or (cb is not None and gn - max(cb, dau) > 15):  #: Biết rồi mà giảm nhẹ chậm thì phải tập lùi bản cho quen tay.
        khuyen.append("tập lùi bản")
    if nghi is not None:
        khuyen.append("thả từ từ")
    return {"bat_dau": dau, "ket_thuc": None if j is None else so_lieu[j][0], "biet_sau": biet,
            "cam_mau_sau": None if gn is None else gn - dau, "hong": hong,
            "ngan_sach": round(hong / (sum(t for _, t, _ in so_lieu) * cho_hong), 3), "nghi": nghi, "loi_khuyen": khuyen}  #: Sự cố này ăn mất bao nhiêu phần của ngân sách lỗi.
