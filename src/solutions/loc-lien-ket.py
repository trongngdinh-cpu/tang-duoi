import re
from urllib.parse import urlsplit

def loc(md, cho_phep):
    def duoc(url):
        try:
            u = urlsplit(url)
        except ValueError:
            return False
        mien = u.hostname or ""
        return u.scheme == "https" and any(mien == c or mien.endswith("." + c) for c in cho_phep)

    def thay(m):
        if duoc(m[3]):
            return m[0]
        return m[2] if m[1] else f"{m[2]} (đã bỏ liên kết)"

    return re.sub(r"(!?)\[([^\]]*)\]\(([^)\s]*)\)", thay, md)
