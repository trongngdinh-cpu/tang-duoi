import re

def tiep(header, sinh):
    m = re.fullmatch(r"([0-9a-f]{2})-([0-9a-f]{32})-([0-9a-f]{16})-([0-9a-f]{2})(-.*)?", header or "")  #: Header sai dạng thì bỏ, bắt đầu một chuyến mới, không báo lỗi cho người dùng.
    if m and (m[1] == "ff" or not int(m[2], 16) or not int(m[3], 16) or (m[1] == "00" and m[5])):
        m = None
    chuyen = m[2] if m else sinh(32)  #: Mã chuyến giữ nguyên qua mọi dịch vụ, mỗi bước có mã riêng của nó.
    buoc = sinh(16)
    ghi = bool(int(m[4], 16) & 1) if m else True
    return {"chuyen": chuyen, "buoc": buoc, "cha": m[3] if m else None, "ghi": ghi,
            "header": f"00-{chuyen}-{buoc}-{'01' if ghi else '00'}"}


def cay(buoc):
    co, con = {b["buoc"] for b in buoc}, {}
    for b in sorted(buoc, key=lambda b: (b["dau"], b["buoc"])):
        con.setdefault(b["cha"] if b["cha"] in co else None, []).append(b)  #: Bước có cha bị thất lạc thì đưa lên làm gốc, không để biến mất.
    ra = []

    def di(b, sau):
        phu, toi = 0, b["dau"]
        for c in con.get(b["buoc"], []):
            d, e = max(c["dau"], toi), min(c["cuoi"], b["cuoi"])
            if e > d:
                phu += e - d
                toi = e
        ra.append((sau, b["ten"], b["cuoi"] - b["dau"] - phu))  #: Thời gian của riêng nó, đã trừ phần các bước con.
        for c in con.get(b["buoc"], []):
            di(c, sau + 1)

    for g in con.get(None, []):
        di(g, 0)
    return ra
