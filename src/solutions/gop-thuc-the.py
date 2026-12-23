import difflib
import re
import unicodedata

DEM = ["cong ty", "dai hoc", "anh", "chi", "ong", "ba", "ts", "ths", "gs", "pgs", "truong", "dh"]

def gop(ten, giong=0.85, khac=()):
    def tho(t):
        t = "".join(c for c in unicodedata.normalize("NFD", t.lower()) if not unicodedata.combining(c)).replace("đ", "d")
        return " ".join(re.sub(r"[^\w\s]|_", " ", t).split())

    def bo(t):
        while (d := next((d for d in DEM if t.startswith(d + " ")), None)):  #: Bỏ các chữ đi kèm như "ông", "công ty", có thể có nhiều chữ liên tiếp.
            t = t[len(d) + 1:]
        return t

    T, B = [tho(t) for t in ten], [bo(tho(t)) for t in ten]
    tat = [t.split() for t in T]
    tat = ["".join(w[0] for w in x) if len(x) > 1 else None for x in tat]
    so = [set(re.findall(r"\d+", t)) for t in T]

    def mot(i, j):
        if B[i] == B[j]:
            return True
        if (tat[i] and tat[i] == T[j].replace(" ", "")) or (tat[j] and tat[j] == T[i].replace(" ", "")):  #: Tên viết tắt: chữ đầu của từng tiếng ghép lại bằng tên kia.
            return True
        return so[i] == so[j] and difflib.SequenceMatcher(None, B[i], B[j]).ratio() >= giong  #: Gần giống nhau nhưng khác con số thì là hai thứ khác nhau.

    nhom = [[i] for i in range(len(ten))]
    o = {i: g for i, g in enumerate(nhom)}
    cam = {frozenset(c) for c in khac}
    for i in range(len(ten)):
        for j in range(i + 1, len(ten)):
            a, b = o[i], o[j]
            if a is b or not mot(i, j) or any(frozenset((ten[x], ten[y])) in cam for x in a for y in b):  #: Có cặp đã được ghi là khác nhau thì cả hai nhóm không được gộp.
                continue
            a += b
            for x in b:
                o[x] = a
    ra = []
    for i in range(len(ten)):
        if min(o[i]) == i:
            ra.append([ten[x] for x in sorted(o[i])])
    return ra
