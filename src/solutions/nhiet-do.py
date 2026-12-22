class NhietKe:
    def __init__(self, c):
        self.c = c

    def sang_f(self):
        return self.c * 9 / 5 + 32

    def am_hon(self, khac):
        return self.c > khac.c
