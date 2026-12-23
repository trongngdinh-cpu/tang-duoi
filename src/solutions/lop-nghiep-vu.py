class KhongCoGhe(Exception):  #: Mỗi tình huống một loại lỗi riêng, đặt tên bằng ngôn ngữ của rạp phim chứ không phải của HTTP.
    pass


class GheDaBan(Exception):
    pass


class BanVe:
    def __init__(self, kho, gio):
        self.kho, self.gio = kho, gio  #: Cả kho dữ liệu lẫn **đồng hồ** đều đưa từ ngoài vào. Test đặt giờ nào cũng được.

    def dat(self, so, ai, gio_chieu):
        luc = self.gio()  #: Hỏi giờ đúng một lần rồi dùng lại. Hỏi hai lần thì có thể ra hai giờ khác nhau.
        if luc >= gio_chieu:  #: Luật thứ nhất.
            raise ValueError("đã tới giờ chiếu")
        ghe = self.kho.ghe(so)
        if ghe is None:  #: Luật thứ hai: ghế phải có thật.
            raise KhongCoGhe(so)
        if ghe["ai"] is not None:  #: Luật thứ ba: chưa ai đặt.
            raise GheDaBan(so)
        tien = ghe["gia"] * 80 // 100 if gio_chieu - luc >= 60 else ghe["gia"]  #: Đặt sớm từ 60 phút thì giảm 20%. Dùng số nguyên và `//` để không lệch đồng lẻ.
        self.kho.luu({"ghe": so, "ai": ai, "tien": tien, "luc": luc})  #: Mọi luật qua hết rồi mới ghi.
        return tien
