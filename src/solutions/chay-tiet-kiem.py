import hashlib
import json

class Chay:
    def __init__(self, model, kho):
        self.model, self.kho = model, kho

    def chay(self, cau_hinh, ca, thu_tu=None):
        ra, goi = {}, 0
        for i in ca if thu_tu is None else thu_tu:
            k = hashlib.sha256(json.dumps([cau_hinh, ca[i]], sort_keys=True, ensure_ascii=False).encode()).hexdigest()  #: Mã gồm cả cấu hình lẫn nội dung ca. Đổi một chữ trong prompt là mọi ca phải chạy lại, đổi một ca thì chỉ ca đó.
            if k not in self.kho:
                goi += 1
                try:
                    self.kho[k] = self.model(cau_hinh, ca[i])
                except Exception:
                    ra[i] = None  #: Lỗi thì không ghi vào kho, để lần sau được chạy lại.
                    continue
            ra[i] = self.kho[k]
        return ra, goi
