def tach(url):
    giao_thuc, _, con = url.partition("://")
    con, _, ts = con.partition("?")
    may, gach, duong = con.partition("/")
    may, _, cong = may.partition(":")
    return {
        "giao_thuc": giao_thuc,
        "may": may,
        "cong": int(cong) if cong else {"https": 443, "http": 80}[giao_thuc],
        "duong": gach + duong or "/",
        "tham_so": {k: v for k, _, v in (p.partition("=") for p in ts.split("&") if p)},
    }
