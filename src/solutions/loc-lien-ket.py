import re
from urllib.parse import urlsplit

def loc(md, cho_phep):
    def duoc(url):
        try:
            u = urlsplit(url)
        except ValueError:
            return False
        mien = u.hostname or ""
        return u.scheme == "https" and any(mien == c or mien.endswith("." + c) for c in cho_phep)  #: So **tên miền**, không tìm chữ trong URL. `trusted.com.evil.com` có chứa tên quen mà vẫn là miền lạ.

    def thay(m):
        if duoc(m[3]):
            return m[0]
        return m[2] if m[1] else f"{m[2]} (đã bỏ liên kết)"  #: Ảnh thì bỏ hẳn, vì trình duyệt tự tải ảnh và gửi dữ liệu đi mà không cần ai bấm.

    return re.sub(r"(!?)\[([^\]]*)\]\(([^)\s]*)\)", thay, md)
