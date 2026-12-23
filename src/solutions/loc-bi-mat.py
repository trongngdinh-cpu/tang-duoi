import math
import re
from collections import Counter

LOAI = [("aws", r"AKIA[A-Z0-9]{16}"), ("github", r"ghp_[A-Za-z0-9]{36}"), ("khoa-rieng", r"-----BEGIN[A-Z ]*PRIVATE KEY-----"), ("openai", r"sk-[A-Za-z0-9_-]{20,}")]
NGHI = re.compile(r"""\w*(?:key|secret|token|password)\w*["']?\s*[=:]\s*(?:"([^"\s]{16,})"|'([^'\s]{16,})')""", re.I)

def entropy(s):
    return -sum(n / len(s) * math.log2(n / len(s)) for n in Counter(s).values())  #: Chuỗi càng lộn xộn thì entropy càng cao. Khóa thật là chuỗi ngẫu nhiên, còn `password = "doi-cho-nay-sau"` thì không.


def quet(chu, bo_qua=()):
    ra = []
    for i, d in enumerate(chu.splitlines(), 1):
        if "quet:bo-qua" in d:
            continue
        thay = [(m.start(), m.end(), loai, m[0]) for loai, r in LOAI for m in re.finditer(r, d)]  #: Loại khóa có dạng cố định thì nhận ra ngay từ mấy chữ đầu.
        for m in NGHI.finditer(d):
            n = 1 if m[1] else 2
            a, b = m.span(n)
            if entropy(m[n]) >= 3.5 and not any(a < y and x < b for x, y, *_ in thay):
                thay.append((a, b, "nghi", m[n]))
        ra += [(i, loai, s[:4] + "...") for _, _, loai, s in sorted(thay) if not any(q in s for q in bo_qua)]  #: Chỉ in 4 ký tự đầu. In cả khóa ra log của CI là lại làm lộ thêm lần nữa.
    return ra
