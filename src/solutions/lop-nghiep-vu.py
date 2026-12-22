class KhongCoGhe(Exception):
    pass


class GheDaBan(Exception):
    pass


class BanVe:
    def __init__(self, kho, gio):
        self.kho, self.gio = kho, gio

    def dat(self, so, ai, gio_chieu):
        luc = self.gio()
        if luc >= gio_chieu:
            raise ValueError("đã tới giờ chiếu")
        ghe = self.kho.ghe(so)
        if ghe is None:
            raise KhongCoGhe(so)
        if ghe["ai"] is not None:
            raise GheDaBan(so)
        tien = ghe["gia"] * 80 // 100 if gio_chieu - luc >= 60 else ghe["gia"]
        self.kho.luu({"ghe": so, "ai": ai, "tien": tien, "luc": luc})
        return tien
