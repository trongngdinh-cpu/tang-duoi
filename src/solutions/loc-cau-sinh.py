from collections import Counter

def loc(cap, tim, tra_loi, toi_da_trung=0.6):
    chuan = lambda s: " ".join(str(s).lower().split())
    tu = lambda s: {w for w in (x.strip(".,?!:;\"()") for x in s.lower().split()) if w}
    giu, ly_do, da = [], Counter(), set()

    def hong(c):
        h = c["hoi"]
        if chuan(h) in da:
            return "trung"
        if not h.strip().endswith("?") or len(h.split()) < 4:
            return "dang"
        if any(x in h.lower() for x in ("đoạn", "văn bản trên", "bài viết này", "theo tác giả")):
            return "nhac doan"
        if len(tu(h) & tu(c["doan"])) / len(tu(h)) > toi_da_trung:
            return "chep"
        if chuan(tra_loi(h, None)) == chuan(c["dap"]):
            return "tu biet"
        if chuan(tra_loi(h, c["doan"])) != chuan(c["dap"]):
            return "khong ro"
        return None

    for c in cap:
        l = hong(c)
        if l:
            ly_do[l] += 1
        else:
            giu.append(c)
            da.add(chuan(c["hoi"]))
    return giu, dict(ly_do)
