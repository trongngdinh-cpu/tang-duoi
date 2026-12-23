from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

def chuan(url):
    u = urlsplit(url)
    mien = (u.hostname or "").removeprefix("www.")  #: `hostname` đã được đổi sang chữ thường.
    if u.port not in (None, 80, 443):
        mien += f":{u.port}"
    ts = sorted((k, v) for k, v in parse_qsl(u.query, keep_blank_values=True) if not k.startswith("utm_") and k not in ("fbclid", "gclid", "ref"))  #: Bỏ các tham số theo dõi quảng cáo, xếp lại phần còn lại cho cùng thứ tự.
    return urlunsplit(("https", mien, u.path.rstrip("/"), urlencode(ts), ""))  #: Bỏ phần sau dấu `#`, vì nó chỉ là vị trí trong cùng một trang.
