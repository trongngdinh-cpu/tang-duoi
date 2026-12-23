import re
import unicodedata

DAU_THANH = dict.fromkeys(map(ord, "\u0300\u0301\u0303\u0309\u0323"))

def van(tieng):
    t = unicodedata.normalize("NFC", unicodedata.normalize("NFD", tieng.lower()).translate(DAU_THANH))  #: Bỏ dấu thanh nhưng giữ dấu mũ và dấu móc, vì vần chỉ xét âm chính.
    return re.sub(r"^(ngh|ng|nh|gh|gi|kh|ph|th|tr|ch|qu|[bcdđghklmnpqrstvx])", "", t)  #: Bỏ phụ âm đầu, còn lại là vần. Phụ âm dài phải đứng trước trong danh sách để `ngh` không bị nhận nhầm thành `ng`.

def cham(tho):
    dong = [d for d in (re.findall(r"[^\W\d_]+", d) for d in tho.split("\n")) if d]
    if not dong:
        return 0.0, 0.0
    dung = [len(d) == (8 if i % 2 else 6) for i, d in enumerate(dong)]
    cap = [van(a[5]) == van(b[5]) for a, b, x, y in zip(dong[::2], dong[1::2], dung[::2], dung[1::2]) if x and y]  #: Tiếng thứ sáu của câu lục phải vần với tiếng thứ sáu của câu bát.
    return round(sum(dung) / len(dung), 2), round(sum(cap) / len(cap), 2) if cap else 0.0
