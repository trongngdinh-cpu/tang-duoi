"""Kiểm trích dẫn bằng code: nguồn có thật được đọc không, câu trích có thật nằm trong đó không."""
import re
import unicodedata


def gon(s: str) -> str:
    return " ".join(re.sub(r"[^\w\s]", " ", unicodedata.normalize("NFC", s).lower()).split())


def cau(chu: str) -> list[str]:
    """Tách câu, nhưng dấu chấm nằm trong ngoặc kép thì không kết thúc câu."""
    trong = re.compile(r"\"[^\"\n]*\"|“[^”\n]*”")
    giau = trong.sub(lambda m: "\0" * len(m[0]), chu)
    ra, dau = [], 0
    for m in re.finditer(r"(?<=[.!?])\s+(?=\S)|\n+", giau):
        ra.append(chu[dau:m.start()])
        dau = m.end()
    return [c.strip() for c in [*ra, chu[dau:]] if c.strip()]


def kiem(chu: str, da_doc: dict[str, str]) -> dict:
    """Mỗi ý phải có dạng: ... "câu trích nguyên văn" [url]. Trả về từng loại vấn đề."""
    ra = {"nguon_la": [], "trich_sai": [], "khong_nguon": [], "tot": 0}
    kho = {u: gon(t) for u, t in da_doc.items()}
    for c in cau(chu):
        nguon = re.findall(r"\[(https?://[^\]\s]+)\]", c)
        if not nguon:
            if re.search(r"\d", c) or len(c.split()) >= 8:
                ra["khong_nguon"].append(c)
            continue
        la = [u for u in nguon if u not in kho]
        if la:
            ra["nguon_la"] += la
            continue
        trich = re.findall(r"[\"“]([^\"”]+)[\"”]", c)
        if trich and all(any(gon(t) in kho[u] for u in nguon) for t in trich):
            ra["tot"] += 1
        else:
            ra["trich_sai"].append(c)
    return ra
