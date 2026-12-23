import json
import math
from pathlib import Path

class So:
    def __init__(self, duong_dan):
        self.file = Path(duong_dan)

    def _doc(self):  #: Đọc lại toàn bộ sổ. File chưa có thì coi như sổ trống.
        ra = []
        if self.file.exists():
            for d in self.file.read_text(encoding="utf-8").splitlines():
                try:
                    ra.append(json.loads(d))
                except json.JSONDecodeError:  #: Dòng bị cắt cụt do lần trước chết giữa chừng thì bỏ qua, không làm hỏng cả sổ.
                    pass
        return ra

    def ghi(self, cau_hinh, diem, **them):
        i = max((d["id"] for d in self._doc()), default=0) + 1  #: Số thứ tự tiếp theo.
        cu = self.file.read_text(encoding="utf-8") if self.file.exists() else ""
        with open(self.file, "a", encoding="utf-8") as f:
            if cu and not cu.endswith("\n"):  #: Dòng cuối bị cụt thì xuống dòng trước, để không dính vào nhau.
                f.write("\n")
            f.write(json.dumps({"id": i, "cau_hinh": cau_hinh, "diem": diem, **them}, ensure_ascii=False) + "\n")  #: Mỗi lần chạy một dòng JSON, ghi **nối** vào cuối.
        return i

    def tot_nhat(self, ten, cao=True):
        co = [d for d in self._doc() if not math.isnan(d["diem"].get(ten, math.nan))]  #: Chỉ xét những lần có đo thước này, và không phải `nan`.
        if not co:
            return None
        return (max if cao else min)(co, key=lambda d: d["diem"][ten])  #: Chọn hàm `max` hay `min` tùy thước đo càng cao càng tốt hay ngược lại.

    def khac(self, a, b):
        theo = {d["id"]: d["cau_hinh"] for d in self._doc()}
        x, y = theo[a], theo[b]
        return {k: (x.get(k), y.get(k)) for k in {**x, **y} if x.get(k) != y.get(k)}  #: Gộp key của cả hai cấu hình, chỉ giữ những key khác nhau.
