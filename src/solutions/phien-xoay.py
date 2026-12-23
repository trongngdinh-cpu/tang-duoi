import hashlib

class HetPhien(Exception):
    pass


class BiTrom(Exception):
    pass


class Phien:
    def __init__(self, sinh, dong_ho, song=2592000):
        self.sinh, self.dong_ho, self.song = sinh, dong_ho, song
        self.tk, self.ho = {}, {}

    def _bam(self, t):
        return hashlib.sha256(t.encode()).hexdigest()

    def _cap(self, h):
        t = self.sinh()
        self.tk[self._bam(t)] = [h, None]  #: Chỉ lưu bản băm. Lộ database thì kẻ trộm cũng không có token để dùng.
        return t

    def mo(self, nguoi):
        h = len(self.ho)
        self.ho[h] = [nguoi, self.dong_ho(), True]
        return self._cap(h)

    def doi(self, token):
        o, gio = self.tk.get(self._bam(token)), self.dong_ho()
        if o is None:
            raise HetPhien("token lạ")
        nguoi, luc, song = self.ho[o[0]]
        if not song or gio >= luc + self.song:
            raise HetPhien("phiên đã kết thúc")
        if o[1] is None:
            o[1] = gio
        elif gio - o[1] > 10:  #: Chừa 10 giây cho trường hợp mạng chậm gửi lại. Quá lâu mà token cũ còn xuất hiện nghĩa là có hai người cùng giữ nó.
            self.ho[o[0]][2] = False  #: Không biết ai là chủ thật nên khóa **cả** phiên, bắt đăng nhập lại.
            raise BiTrom("token đã dùng lại xuất hiện")
        return nguoi, self._cap(o[0])

    def dong(self, token):
        o = self.tk.get(self._bam(token))
        if o:
            self.ho[o[0]][2] = False

    def dong_het(self, nguoi):
        ds = [h for h in self.ho.values() if h[0] == nguoi and h[2]]
        for h in ds:  #: Đăng xuất mọi thiết bị, và trả về đã đóng bao nhiêu phiên.
            h[2] = False
        return len(ds)
