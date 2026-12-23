class DungSom:
    def __init__(self, kien_nhan=3, toi_thieu=0.0):
        self.kien_nhan, self.toi_thieu = kien_nhan, toi_thieu
        self.loss_tot, self.epoch_tot, self.dem = float("inf"), None, 0

    def xem(self, epoch, loss):
        if loss < self.loss_tot - self.toi_thieu:  #: Phải tốt hơn ít nhất `toi_thieu` mới tính là tiến bộ, để dao động nhỏ không đánh lừa.
            self.loss_tot, self.epoch_tot, self.dem = loss, epoch, 0  #: Nhớ epoch tốt nhất để lát nữa quay về, vì lúc dừng thì mô hình đã kém đi rồi.
        else:
            self.dem += 1
        return self.dem >= self.kien_nhan  #: Chờ đủ `kien_nhan` lần không khá hơn thì dừng.
