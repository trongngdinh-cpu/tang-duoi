import re
import unicodedata

def bo_dau(s):
    s = "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c))  #: NFD tách `ấ` thành chữ và các dấu rời, rồi bỏ dấu đi.
    return s.replace("đ", "d")  #: `đ` là một chữ riêng, không tách được, phải thay bằng tay.

def tach(s):
    return set(re.findall(r"\w+", unicodedata.normalize("NFC", s).lower()))

def tim(kho, hoi):
    ra = []
    for i, cau in enumerate(kho):
        co = tach(cau)
        khong = {bo_dau(t) for t in co}
        if all(t in co or (t == bo_dau(t) and t in khong) for t in tach(hoi)):  #: Gõ có dấu thì phải khớp đúng dấu. Gõ không dấu thì khớp mọi dấu.
            ra.append(i)
    return ra
