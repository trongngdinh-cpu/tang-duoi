from collections import deque

class NganSach:
    def __init__(self, ti_le=0.1, toi_thieu=3, cua_so=60):
        self.ti_le, self.toi_thieu, self.cua_so = ti_le, toi_thieu, cua_so
        self.moi, self.lai = deque(), deque()

    def _don(self, luc):
        for d in (self.moi, self.lai):
            while d and d[0] <= luc - self.cua_so:  #: Chỉ tính trong một cửa sổ thời gian gần đây.
                d.popleft()

    def yeu_cau(self, luc):
        self._don(luc)
        self.moi.append(luc)

    def duoc_thu(self, luc):
        self._don(luc)
        if len(self.lai) >= max(self.toi_thieu, self.ti_le * len(self.moi)):  #: Số lần thử lại không vượt quá 10% số yêu cầu mới. Nhờ vậy lúc bên kia quá tải, ta không dồn thêm tải vào.
            return False
        self.lai.append(luc)
        return True
