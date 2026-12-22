class MinStack:
    def __init__(self):
        self.st = []

    def day(self, x):
        self.st.append((x, min(x, self.st[-1][1]) if self.st else x))

    def lay(self):
        return self.st.pop()[0]

    def dinh(self):
        return self.st[-1][0]

    def nho_nhat(self):
        return self.st[-1][1]
