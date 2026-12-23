class NhacHoc:
    def __init__(self, gui, lay_gio):  #: Nhận cách gửi và cách xem giờ từ ngoài. Chạy thật thì đưa hàm gửi thật, test thì đưa hàm giả và một giờ cố định.
        self.gui = gui
        self.lay_gio = lay_gio

    def nhac(self, ten):
        if 7 <= self.lay_gio() < 22:  #: Gọi `self.lay_gio()` mỗi lần cần, không cất giờ lúc tạo object. Cất lại thì sẽ mãi là giờ cũ.
            self.gui(f"{ten} ơi, tới giờ học rồi")
            return True
        return False
