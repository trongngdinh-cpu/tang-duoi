class BaoTin:
    def __init__(self):
        self.d = {}

    def nghe(self, su_kien, ham):
        muc = [ham]  #: Bọc hàm trong một list riêng. Nhờ vậy đăng ký cùng một hàm hai lần vẫn phân biệt được từng lần.
        ds = self.d.setdefault(su_kien, [])
        ds.append(muc)

        def huy():
            ds[:] = [m for m in ds if m is not muc]  #: `is not` so đúng món đồ, nên hủy lần nào thì chỉ gỡ lần đó.
        return huy

    def phat(self, su_kien, *args):
        loi = []
        for (ham,) in list(self.d.get(su_kien, [])):  #: `list(...)` chép ra trước, vì người nghe có thể hủy đăng ký ngay trong lúc đang báo tin.
            try:
                ham(*args)
            except Exception as e:  #: Một người nghe hỏng không được làm người khác mất tin.
                loi.append(e)
        return loi
