class NhietKe:
    def __init__(self, c):
        self.c = c  #: Chỉ cất độ C. Độ F tính ra khi cần, vì cất cả hai thì sớm muộn cũng có lúc chúng lệch nhau.

    def sang_f(self):
        return self.c * 9 / 5 + 32

    def am_hon(self, khac):
        return self.c > khac.c  #: `khac` là một nhiệt kế khác, nên phải lấy `.c` của nó ra mới so được.
