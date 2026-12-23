class Moc:
    def __init__(self, so_tay, ten):
        self.so_tay = so_tay
        self.ten = ten

    def __enter__(self):
        self.so_tay.append(f"vào {self.ten}")
        return self

    def __exit__(self, *loi):
        self.so_tay.append(f"ra {self.ten}")
