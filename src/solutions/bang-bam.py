class BangBam:
    def __init__(self):
        self.ngan = [[] for _ in range(8)]  #: Tám ngăn, mỗi ngăn là một list riêng. Viết `[[]] * 8` là sai: đó là tám nhãn cho **cùng một** list.
        self.n = 0

    def _ngan_cua(self, key):  #: Từ key ra ngăn. Viết một chỗ, dùng ở mọi thao tác.
        return self.ngan[hash(key) % len(self.ngan)]

    def dat(self, key, value):
        ngan = self._ngan_cua(key)
        for cap in ngan:  #: Dò trong ngăn, chỉ vài phần tử.
            if cap[0] == key:
                cap[1] = value  #: Key đã có thì sửa giá trị. Vì vậy mỗi cặp phải là list, không phải tuple.
                return
        ngan.append([key, value])  #: Key mới.
        self.n += 1
        if self.n > len(self.ngan):  #: Số key vượt số ngăn thì nới rộng.
            cu = self.ngan
            self.ngan = [[] for _ in range(2 * len(cu))]  #: Gấp đôi số ngăn.
            for ngan in cu:
                for cap in ngan:
                    self._ngan_cua(cap[0]).append(cap)  #: Tính **lại** chỗ của từng cặp, vì phép chia lấy dư giờ chia cho số khác.

    def lay(self, key, mac_dinh=None):
        for k, v in self._ngan_cua(key):  #: Tìm: tới đúng ngăn, so key thật.
            if k == key:
                return v
        return mac_dinh

    def xoa(self, key):
        ngan = self._ngan_cua(key)
        for i, (k, _) in enumerate(ngan):
            if k == key:
                ngan.pop(i)  #: Xóa khỏi ngăn. Phải `return` ngay, không được dò tiếp trên list vừa bị sửa.
                self.n -= 1
                return
        raise KeyError(key)  #: Dò hết ngăn mà không thấy.

    def __len__(self):
        return self.n
