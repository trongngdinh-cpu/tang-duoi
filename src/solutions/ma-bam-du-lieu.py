import hashlib
import json

def van_tay(dong):
    chu = sorted(json.dumps(d, sort_keys=True, ensure_ascii=False) for d in dong)  #: `sort_keys` để đổi thứ tự cột không làm đổi mã, xếp các dòng để đổi thứ tự dòng cũng vậy. Chỉ đổi **nội dung** mới ra mã khác.
    return hashlib.sha256("".join(c + "\n" for c in chu).encode()).hexdigest()[:12]
