class Kho:
    def __init__(self, nhung, giong=0.9):
        self.nhung, self.giong, self.o = nhung, giong, {}

    def ghi(self, khoa, noi_dung, luc):
        v = self.nhung(noi_dung)
        if khoa in self.o:
            if luc < self.o[khoa][2]:  #: Tin cũ tới muộn thì không được đè lên tin mới hơn.
                return "bo qua"
            self.o[khoa] = noi_dung, v, luc
            return "sua"
        for k, (_, u, l) in list(self.o.items()):
            if sum(a * b for a, b in zip(u, v)) >= self.giong:  #: Khác khóa nhưng cùng một ý thì gộp lại, để trí nhớ không đầy bản sao.
                if l <= luc:
                    del self.o[k]
                    self.o[khoa] = noi_dung, v, luc
                return "gop"
        self.o[khoa] = noi_dung, v, luc
        return "them"

    def xoa(self, khoa):
        return self.o.pop(khoa, None) is not None

    def tim(self, hoi, k, luc, nua_doi=30):
        q = self.nhung(hoi)
        ds = [(sum(a * b for a, b in zip(q, v)) * 0.5 ** ((luc - l) / nua_doi), l, n) for n, v, l in self.o.values()]  #: Điểm giống nhân với độ mới: cứ 30 ngày thì giảm còn một nửa.
        return [n for d, _, n in sorted(ds, key=lambda x: (-x[0], -x[1])) if d > 0][:k]
