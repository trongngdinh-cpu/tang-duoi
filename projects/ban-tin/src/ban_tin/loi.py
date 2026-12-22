"""Lõi của chương trình: hàm thuần, không đọc file, không gọi mạng, không in."""
import re
from dataclasses import dataclass, replace

THAO_LUAN = "https://news.ycombinator.com/item?id="
GIO = 3600
# Bài mới cần vài giờ mới có điểm, nên cộng thêm 2 giờ để bài vừa đăng không vọt lên đầu
GIO_CONG_THEM = 2
DO_GIAM = 1.8


@dataclass(frozen=True)
class Bai:
    id: int
    tieu_de: str
    link: str
    diem: int
    luc: int


def tu_json(d: dict | None) -> Bai | None:
    if not d or d.get("type") != "story" or d.get("deleted") or d.get("dead"):
        return None
    tieu_de = (d.get("title") or "").strip()
    if not tieu_de:
        return None
    return Bai(d["id"], tieu_de, d.get("url") or f"{THAO_LUAN}{d['id']}", d.get("score", 0), d.get("time", 0))


def loc(ds: list[Bai], tu_khoa: list[str], diem_toi_thieu: int = 0) -> list[Bai]:
    mau = re.compile(r"\b(" + "|".join(map(re.escape, tu_khoa)) + r")\b", re.IGNORECASE) if tu_khoa else None
    return [b for b in ds if b.diem >= diem_toi_thieu and (mau is None or mau.search(b.tieu_de))]


def diem_nong(b: Bai, bay_gio: float) -> float:
    gio = max(0.0, bay_gio - b.luc) / GIO
    return b.diem / (gio + GIO_CONG_THEM) ** DO_GIAM


def xep_hang(ds: list[Bai], bay_gio: float) -> list[Bai]:
    return sorted(ds, key=lambda b: (-diem_nong(b, bay_gio), b.id))


def gop(cu: list[Bai], moi: list[Bai]) -> list[Bai]:
    theo_id = {b.id: b for b in cu}
    for b in moi:
        truoc = theo_id.get(b.id)
        theo_id[b.id] = replace(b, diem=max(b.diem, truoc.diem)) if truoc else b
    return list(theo_id.values())


def ra_markdown(ds: list[Bai], ngay: str) -> str:
    dong = [f"# Bản tin {ngay}", ""]
    for i, b in enumerate(ds, start=1):
        ten = b.tieu_de.replace("[", "\\[").replace("]", "\\]")
        dong.append(f"{i}. [{ten}]({b.link}), {b.diem} điểm")
    if not ds:
        dong.append("Hôm nay không có tin nào khớp với chủ đề của bạn.")
    return "\n".join(dong) + "\n"
