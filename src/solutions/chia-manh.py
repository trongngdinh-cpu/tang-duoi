def tim_tren_manh(manh, dieu_kien, khoa_chia):
    doc = [manh[dieu_kien[khoa_chia] % len(manh)]] if khoa_chia in dieu_kien else manh
    return [h for m in doc for h in m if all(h.get(k) == v for k, v in dieu_kien.items())], len(doc)
