class Queue2:
    def __init__(self):
        self.vao, self.ra = [], []

    def them(self, x):
        self.vao.append(x)

    def lay(self):
        if not self.ra:
            while self.vao:
                self.ra.append(self.vao.pop())
        return self.ra.pop()

    def __len__(self):
        return len(self.vao) + len(self.ra)
