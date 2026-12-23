import re
import unicodedata

def tu_khoa(s):
    s = unicodedata.normalize("NFC", s).lower()
    bo_dau = lambda t: "".join(c for c in unicodedata.normalize("NFD", t) if not unicodedata.combining(c)).replace("đ", "d")
    ra, cu = {}, None

    def cong(t, w):
        ra[t] = round(ra.get(t, 0) + w, 1)

    for m in re.finditer(r"[^\W_]+(?:[-.][^\W_]+)*", s):  #: Giữ nguyên các mã như `AB-12` hay `3.14`, không cắt ở dấu gạch hoặc dấu chấm.
        t = m[0]
        cong(t, 1)
        if any(c.isalpha() for c in t):
            cong("~" + bo_dau(t), 0.3)  #: Thêm bản không dấu với điểm thấp hơn, để người gõ không dấu vẫn tìm ra.
        if cu and cu[0].isalpha() and t.isalpha() and s[cu.end():m.start()].isspace():
            cong(f"{cu[0]}_{t}", 1.5)  #: Hai tiếng liền nhau ghép thành một từ, vì tiếng Việt có rất nhiều từ hai tiếng. `học_sinh` nói rõ hơn `học` và `sinh` để rời.
        cu = m
    return ra
