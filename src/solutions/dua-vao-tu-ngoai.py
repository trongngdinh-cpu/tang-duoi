class NhacHoc:
    def __init__(self, gui, lay_gio):
        self.gui = gui
        self.lay_gio = lay_gio

    def nhac(self, ten):
        if 7 <= self.lay_gio() < 22:
            self.gui(f"{ten} ơi, tới giờ học rồi")
            return True
        return False
