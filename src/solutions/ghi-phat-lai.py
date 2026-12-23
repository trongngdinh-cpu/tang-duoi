import copy
import hashlib
import json
from collections import Counter

class May:
    def __init__(self, goi, bang, che_do="phat", bo_qua=("api_key",)):
        self.goi, self.bang, self.che_do, self.bo_qua, self.dem = goi, bang, che_do, set(bo_qua), Counter()

    def _loc(self, x):
        if isinstance(x, dict):
            return {k: self._loc(v) for k, v in x.items() if k not in self.bo_qua}  #: Bỏ khóa API và những trường hay đổi, ở mọi tầng, trước khi lưu hay so.
        if isinstance(x, list):
            return [self._loc(v) for v in x]
        return copy.deepcopy(x)

    def __call__(self, req):
        chu = json.dumps(self._loc(req), sort_keys=True, ensure_ascii=False)  #: `sort_keys=True` để đổi thứ tự key không làm request bị coi là mới.
        khoa = hashlib.sha256(chu.encode()).hexdigest()  #: Băm nội dung request làm khóa.
        n = self.dem[khoa]  #: Request này đã gặp mấy lần trong lần chạy này. Gọi lại lần hai thì phát câu trả lời thứ hai.
        self.dem[khoa] += 1
        co = self.bang.get(khoa, [])
        if self.che_do != "ghi" and n < len(co):  #: Có trong băng thì phát lại.
            return copy.deepcopy(co[n])
        if self.che_do == "phat":  #: Chế độ phát mà không có băng: báo lỗi, tuyệt đối không gọi mạng.
            raise KeyError(f"chưa ghi băng cho request: {chu[:60]}")
        r = self.goi(req)  #: Gọi thật.
        if self.che_do == "ghi" and n == 0:  #: Chế độ ghi thì xóa băng cũ của request này trước khi ghi mới.
            self.bang[khoa] = []
        self.bang.setdefault(khoa, []).append(self._loc(r))
        return copy.deepcopy(r)

    def thua(self):  #: Những băng không ai dùng tới nữa, để dọn.
        return [k for k in self.bang if not self.dem[k]]
