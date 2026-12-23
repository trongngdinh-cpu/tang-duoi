import inspect
import operator
from functools import reduce

class Khoi:
    def __init__(self, f):
        self.buoc = [f]  #: Một khối là danh sách các bước. Nối khối là nối danh sách.

    @staticmethod
    def _tu(k):
        if isinstance(k, Khoi):
            return k
        if isinstance(k, dict):  #: Dict nghĩa là chạy song song nhiều nhánh.
            nhanh = {t: Khoi._tu(v) for t, v in k.items()}
            return Khoi(lambda x: {t: v.goi(x) for t, v in nhanh.items()})
        return Khoi(k)  #: Hàm thường thì tự bọc lại thành khối.

    def __or__(self, khac):  #: Nối thêm vào bên phải. Tạo khối mới, không sửa khối cũ.
        moi = Khoi(None)
        moi.buoc = self.buoc + Khoi._tu(khac).buoc
        return moi

    def __ror__(self, khac):  #: Khi bên **trái** dấu `|` là hàm hay dict thường.
        return Khoi._tu(khac) | self

    @staticmethod
    def _chay(f, x):
        if inspect.isgeneratorfunction(f):  #: Bước sinh ra từng mẩu mà không ở cuối thì phải gom hết lại, vì bước sau cần đầu vào trọn vẹn.
            manh = list(f(x))
            return reduce(operator.add, manh) if manh else None
        return f(x)

    def goi(self, x):
        for f in self.buoc:  #: Chạy lần lượt.
            x = self._chay(f, x)
        return x

    def goi_nhieu(self, xs):
        return [self.goi(x) for x in xs]

    def chay_dan(self, x):
        *dau, cuoi = self.buoc  #: Muốn chữ chảy ra thì chỉ bước **cuối** mới được stream.
        for f in dau:
            x = self._chay(f, x)
        if inspect.isgeneratorfunction(cuoi):
            yield from cuoi(x)
        else:
            yield cuoi(x)
