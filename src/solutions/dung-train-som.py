class DungSom:
    def __init__(self, kien_nhan=3, toi_thieu=0.0):
        self.kien_nhan, self.toi_thieu = kien_nhan, toi_thieu
        self.loss_tot, self.epoch_tot, self.dem = float("inf"), None, 0

    def xem(self, epoch, loss):
        if loss < self.loss_tot - self.toi_thieu:
            self.loss_tot, self.epoch_tot, self.dem = loss, epoch, 0
        else:
            self.dem += 1
        return self.dem >= self.kien_nhan
