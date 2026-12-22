class Moc:
    def __init__(self, so, ten):
        self.so = so
        self.ten = ten

    def __enter__(self):
        self.so.append(f"vào {self.ten}")
        return self

    def __exit__(self, *loi):
        self.so.append(f"ra {self.ten}")
