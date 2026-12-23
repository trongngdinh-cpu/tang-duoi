import re
from ipaddress import ip_address, ip_network

def _ds(x):
    return list(x) if isinstance(x, (list, tuple, set)) else [x]


def _khop(mau, chu, co=0):
    return re.fullmatch(re.escape(mau).replace(r"\*", ".*").replace(r"\?", "."), chu, co | re.S) is not None  #: Chỉ `*` và `?` có nghĩa đặc biệt, mọi ký tự khác phải được hiểu theo nghĩa đen.


PHEP = {"StringEquals": lambda v, g: v == g, "StringLike": lambda v, g: _khop(g, v), "Bool": lambda v, g: v is g,
        "IpAddress": lambda v, g: ip_address(v) in ip_network(g), "NumericLessThan": lambda v, g: v < g}

def _thoa(khi, hc):
    for phep in khi:
        if phep not in PHEP:
            raise ValueError(f"không có phép {phep}")
    return all(k in hc and any(PHEP[p](hc[k], g) for g in _ds(gt)) for p, dk in khi.items() for k, gt in dk.items())  #: Mọi điều kiện đều phải thỏa. Yêu cầu thiếu thông tin thì coi như không thỏa.


def xet(chinh_sach, viec, vat, hoan_canh=None):
    kq = {}
    for i, l in enumerate(chinh_sach):
        if (any(_khop(m, viec, re.I) for m in _ds(l["viec"])) and any(_khop(m, vat) for m in _ds(l["vat"]))
                and _thoa(l.get("khi", {}), hoan_canh or {})):
            kq.setdefault(l["hieu_luc"], i)
    if "Deny" in kq:  #: Cấm luôn thắng, bất kể thứ tự.
        return "Deny", kq["Deny"]
    return ("Allow", kq["Allow"]) if "Allow" in kq else ("Deny", None)  #: Không ai cho phép thì cũng là cấm.


def rong_qua(chinh_sach):
    return [i for i, l in enumerate(chinh_sach) if l["hieu_luc"] == "Allow" and not l.get("khi")
            and any(m == "*" or m.endswith(":*") for m in _ds(l["viec"])) and "*" in _ds(l["vat"])]  #: Vừa được làm mọi việc vừa trên mọi thứ, lại không có điều kiện nào.
