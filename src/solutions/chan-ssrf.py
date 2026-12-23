import ipaddress
import re
from urllib.parse import urljoin, urlsplit

class Chan(Exception):
    def __init__(self, ly_do):
        super().__init__(ly_do)
        self.ly_do = ly_do


def _dang_so(ten):
    """IPv4 viết kiểu gì hệ điều hành cũng hiểu: 127.1, 0x7f000001, 0177.0.0.1. Không phải dạng số thì None."""
    if not re.fullmatch(r"(0x[0-9a-f]*|\d+)(\.(0x[0-9a-f]*|\d+)){0,3}", ten):
        return None
    try:
        so = [int(p, 16) if p.startswith("0x") else int(p, 8) if len(p) > 1 and p[0] == "0" else int(p) for p in ten.split(".")]
    except ValueError:
        raise Chan("tên miền") from None
    if any(x > 255 for x in so[:-1]) or so[-1] >= 256 ** (5 - len(so)):
        raise Chan("tên miền")
    v = so[-1]
    for i, x in enumerate(so[:-1]):
        v += x << (24 - 8 * i)
    return str(ipaddress.IPv4Address(v))


def _an_toan(ip):
    a = ipaddress.ip_address(ip)
    a = getattr(a, "ipv4_mapped", None) or a
    return a.is_global and not a.is_multicast


def _kiem(url, phan_giai, cong):
    u = urlsplit(url)
    if u.scheme not in ("http", "https"):
        raise Chan("giao thức")
    if u.username is not None or u.password is not None:
        raise Chan("đăng nhập")
    ten = (u.hostname or "").rstrip(".")
    if not ten:
        raise Chan("tên miền")
    ips = [ten] if ":" in ten else [x for x in [_dang_so(ten)] if x] or phan_giai(ten)
    if not ips:
        raise Chan("tên miền")
    try:
        c = u.port or (443 if u.scheme == "https" else 80)
    except ValueError:
        raise Chan("cổng") from None
    if c not in cong:
        raise Chan("cổng")
    if not all(_an_toan(i) for i in ips):
        raise Chan("mạng nội bộ")
    return ips[0]


def tai(url, phan_giai, goi, toi_da=5, cong=(80, 443)):
    for _ in range(toi_da + 1):
        ma, dau, than = goi(url, _kiem(url, phan_giai, cong))
        if ma not in (301, 302, 303, 307, 308) or "location" not in dau:
            return url, ma, than
        url = urljoin(url, dau["location"])
    raise Chan("chuyển hướng")
