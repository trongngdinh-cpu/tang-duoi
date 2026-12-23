import re

MAU = [("EMAIL", re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+"), str.lower),
       ("THE", re.compile(r"(?<!\d)\d{4}(?:[ -]?\d{4}){3}(?!\d)"), lambda s: re.sub(r"\D", "", s)),
       ("SDT", re.compile(r"(?<!\d)(?:\+84|0)(?:[ .-]?\d){9}(?!\d)"), lambda s: re.sub(r"\D", "", s.replace("+84", "0", 1)))]


def che(s):
    bang = {}
    for loai, mau, chuan in MAU:
        nhan = {}

        def thay(m):
            k = chuan(m[0])
            if k not in nhan:
                nhan[k] = f"<{loai}_{len(nhan) + 1}>"
                bang[nhan[k]] = m[0]
            return nhan[k]

        s = mau.sub(thay, s)
    return s, bang


def tra(chu, bang):
    return re.sub(r"<[A-Z]+_\d+>", lambda m: bang.get(m[0], m[0]), chu)
