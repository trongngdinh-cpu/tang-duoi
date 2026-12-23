from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

def chuan(url):
    u = urlsplit(url)
    mien = (u.hostname or "").removeprefix("www.")
    if u.port not in (None, 80, 443):
        mien += f":{u.port}"
    ts = sorted((k, v) for k, v in parse_qsl(u.query, keep_blank_values=True) if not k.startswith("utm_") and k not in ("fbclid", "gclid", "ref"))
    return urlunsplit(("https", mien, u.path.rstrip("/"), urlencode(ts), ""))
