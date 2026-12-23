class Queue2:
    def __init__(self):
        self.vao, self.ra = [], []

    def them(self, x):
        self.vao.append(x)

    def lay(self):
        if not self.ra:  #: Chỉ đổ khi stack ra đã **rỗng**. Đổ sớm hơn thì lẫn thứ tự.
            while self.vao:
                self.ra.append(self.vao.pop())  #: Đổ từ stack này sang stack kia làm thứ tự bị đảo lại, thành vào trước ra trước. Mỗi món bị đổ đúng một lần nên tính trung bình vẫn là O(1).
        return self.ra.pop()

    def __len__(self):
        return len(self.vao) + len(self.ra)
