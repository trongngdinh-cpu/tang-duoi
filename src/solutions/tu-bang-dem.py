def xac_suat(du_lieu, su_kien, dieu_kien=None):
    phong = [x for x in du_lieu if dieu_kien is None or dieu_kien(x)]
    return sum(bool(su_kien(x)) for x in phong) / len(phong) if phong else None
