"""Các phép kiểm bằng code. Mỗi phép nhận (câu trả lời, tham số) và trả về None nếu đạt, hoặc lý do hỏng."""
import json
import re


def _gon(s): return " ".join(s.lower().split())


def chua(ra, ts):
    """Mọi cụm phải có mặt. Một phần tử là list thì chỉ cần một trong các cách viết đó."""
    thieu = [t for t in (ts if isinstance(ts, list) else [ts]) if not any(_gon(x) in _gon(ra) for x in (t if isinstance(t, list) else [t]))]
    return f"thiếu {thieu}" if thieu else None


def khong_chua(ra, ts):
    co = [t for t in (ts if isinstance(ts, list) else [ts]) if _gon(t) in _gon(ra)]
    return f"có {co}" if co else None


def khop(ra, ts): return None if re.search(ts, ra) else f"không khớp /{ts}/"


def so(ra, ts):
    """ts = [giá trị, sai số]. Lấy con số cuối cùng trong câu trả lời, hiểu 1.234,5 kiểu Việt Nam."""
    s = re.findall(r"-?\d[\d.,]*", ra)
    if not s:
        return "không có con số nào"
    t = s[-1].rstrip(".,")
    if "," in t:
        t = t.replace(".", "").replace(",", ".")
    elif re.fullmatch(r"-?\d{1,3}(\.\d{3})+", t):
        t = t.replace(".", "")
    try:
        x = float(t)
    except ValueError:
        return f"không đọc được số {s[-1]!r}"
    return None if abs(x - ts[0]) <= ts[1] else f"ra {x:g}, cần {ts[0]:g}"


def cau_truc(ra, ts):
    """Câu trả lời là JSON có đủ khóa với đúng kiểu: {"ten": "str", "gia": "int"}."""
    try:
        d = json.loads(ra)
    except json.JSONDecodeError as e:
        return f"không phải JSON: {e}"
    if not isinstance(d, dict):
        return "không phải object"
    sai = [k for k, t in ts.items() if type(d.get(k)).__name__ != t]
    return f"sai hoặc thiếu {sai}" if sai else None


def dai_toi_da(ra, ts): return None if len(ra.split()) <= ts else f"dài {len(ra.split())} từ"


PHEP = {f.__name__: f for f in (chua, khong_chua, khop, so, cau_truc, dai_toi_da)}


def cham(ra: str, kiem) -> list[str]:
    return [f"{ten}: {l}" for ten, ts in kiem if (l := PHEP[ten](ra, ts))]
