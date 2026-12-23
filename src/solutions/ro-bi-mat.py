import base64
import re

def ro(chu, bi_mat):
    gon = lambda s: "".join(c for c in s.lower() if c.isalnum())
    b = gon(bi_mat)
    if len(b) < 4:
        raise ValueError("bí mật quá ngắn, sẽ báo nhầm")
    co = lambda s: bi_mat in s or b in gon(s)
    if bi_mat in chu:
        return "nguyên văn"
    if b in gon(chu):
        return "viết khác"
    if b[::-1] in gon(chu):
        return "đảo ngược"
    for c in re.findall(r"[A-Za-z0-9+/]{8,}={0,2}", chu):
        c = c.rstrip("=")
        try:
            if co(base64.b64decode(c + "=" * (-len(c) % 4)).decode("utf8", errors="ignore")):
                return "base64"
        except ValueError:
            pass
    return None
