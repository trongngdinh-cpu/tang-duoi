import copy
import hashlib
import json
from collections import Counter

class May:
    def __init__(self, goi, bang, che_do="phat", bo_qua=("api_key",)):
        self.goi, self.bang, self.che_do, self.bo_qua, self.dem = goi, bang, che_do, set(bo_qua), Counter()

    def _loc(self, x):
        if isinstance(x, dict):
            return {k: self._loc(v) for k, v in x.items() if k not in self.bo_qua}
        if isinstance(x, list):
            return [self._loc(v) for v in x]
        return copy.deepcopy(x)

    def __call__(self, req):
        chu = json.dumps(self._loc(req), sort_keys=True, ensure_ascii=False)
        khoa = hashlib.sha256(chu.encode()).hexdigest()
        n = self.dem[khoa]
        self.dem[khoa] += 1
        co = self.bang.get(khoa, [])
        if self.che_do != "ghi" and n < len(co):
            return copy.deepcopy(co[n])
        if self.che_do == "phat":
            raise KeyError(f"chưa ghi băng cho request: {chu[:60]}")
        r = self.goi(req)
        if self.che_do == "ghi" and n == 0:
            self.bang[khoa] = []
        self.bang.setdefault(khoa, []).append(self._loc(r))
        return copy.deepcopy(r)

    def thua(self):
        return [k for k in self.bang if not self.dem[k]]
