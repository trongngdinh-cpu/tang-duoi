"""Đọc bộ ca thử. Sai chỗ nào thì nói rõ dòng nào, đừng để tới lúc chạy mới vỡ."""
import hashlib
import json
from dataclasses import dataclass
from pathlib import Path

from .kiem import PHEP


@dataclass(frozen=True)
class Ca:
    ma: str
    vao: str
    kiem: tuple            # ((tên phép, tham số), ...)
    nhom: str = "chung"
    cam: bool = False      # ca không được phép hỏng


def doc(file: Path) -> list[Ca]:
    ra, da, loi = [], {}, []
    for i, dong in enumerate(Path(file).read_text(encoding="utf-8").splitlines(), 1):
        if not dong.strip():
            continue
        try:
            d = json.loads(dong)
            la = d.keys() - {"ma", "vao", "kiem", "nhom", "cam"}
            if la:
                raise ValueError(f"trường lạ {sorted(la)}")
            if not d.get("kiem"):
                raise ValueError("chưa có phép kiểm nào")
            for k in d["kiem"]:
                if len(k) != 1 or next(iter(k)) not in PHEP:
                    raise ValueError(f"phép kiểm lạ {k}, chỉ có {sorted(PHEP)}")
            if d["ma"] in da:
                raise ValueError(f"trùng mã {d['ma']!r} với dòng {da[d['ma']]}")
            da[d["ma"]] = i
            ra.append(Ca(d["ma"], d["vao"], tuple(next(iter(k.items())) for k in d["kiem"]), d.get("nhom", "chung"), d.get("cam", False)))
        except KeyError as e:
            loi.append(f"dòng {i}: thiếu {e}")
        except (ValueError, TypeError, AttributeError) as e:
            loi.append(f"dòng {i}: {e}")
    if loi or not ra:
        raise ValueError("\n".join(loi) or "bộ ca rỗng")
    return ra


def phien_ban(ds: list[Ca]) -> str:
    """Đổi đáp án là đổi thước đo, nên thước đo có mã riêng."""
    return hashlib.sha256(json.dumps([[c.ma, c.vao, c.kiem, c.cam] for c in sorted(ds, key=lambda c: c.ma)], ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:10]
