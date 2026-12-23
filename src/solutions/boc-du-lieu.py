import re

def boc(ten, noi_dung):
    k = 0
    while True:
        t = f"{ten}-{k}" if k else ten
        if not re.search(r"<\s*/?\s*" + re.escape(t), noi_dung, re.I):
            return f"<{t}>\n{noi_dung}\n</{t}>"
        k += 1
