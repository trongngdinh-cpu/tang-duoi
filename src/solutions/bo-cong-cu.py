import difflib
import inspect

class Bo:
    def __init__(self, max_ky_tu=500):
        self.max, self.ham = max_ky_tu, {}

    def them(self, ham, mo_ta, chon=None):
        if len(mo_ta) < 20 or ham.__name__ in self.ham:  #: Bắt buộc có mô tả tử tế ngay từ lúc đăng ký.
            raise ValueError(f"mô tả quá ngắn hoặc trùng tên: {ham.__name__}")
        self.ham[ham.__name__] = ham, inspect.signature(ham).parameters, chon or {}  #: Lưu hàm, danh sách tham số, và các giá trị được phép chọn.

    def goi(self, ten, doi_so):
        if ten not in self.ham:
            gan = difflib.get_close_matches(ten, self.ham, 1, 0.5)  #: Tên sai thì gợi ý tên gần giống nhất, không có thì liệt kê hết.
            return f"lỗi: không có hàm {ten}, " + (f"ý bạn là {gan[0]}?" if gan else f"hiện có: {', '.join(self.ham)}")
        ham, ts, chon = self.ham[ten]
        thua = [k for k in doi_so if k not in ts]  #: Tham số lạ.
        if thua:
            return f"lỗi: hàm {ten} không có tham số {thua[0]}, chỉ có: {', '.join(ts)}"
        thieu = [k for k, p in ts.items() if p.default is inspect.Parameter.empty and k not in doi_so]  #: Tham số bắt buộc mà không có.
        if thieu:
            return f"lỗi: hàm {ten} thiếu tham số {', '.join(thieu)}"
        for k, gia_tri in chon.items():
            if k in doi_so and doi_so[k] not in gia_tri:  #: Giá trị nằm ngoài danh sách cho phép.
                return f"lỗi: {k} phải là một trong: {', '.join(map(str, gia_tri))}"
        try:
            kq = ham(**doi_so)
        except Exception as e:
            return f"lỗi: {e}"  #: Mọi lỗi đều thành **chữ** cho model đọc.
        if kq is None or kq in ("", [], {}):  #: Trả về chuỗi rỗng thì model không biết là không có gì hay là hỏng. Nói rõ ra.
            return "(không có kết quả)"
        kq = str(kq)
        return kq if len(kq) <= self.max else f"{kq[:self.max]}\n[còn {len(kq) - self.max} ký tự, hãy thu hẹp yêu cầu]"  #: Quá dài thì cắt, và nói còn bao nhiêu để nó biết đường thu hẹp.
