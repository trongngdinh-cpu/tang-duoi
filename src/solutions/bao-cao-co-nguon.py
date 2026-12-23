import re

def bao_cao(cau, trang):
    chuan, tim_so = lambda s: " ".join(s.lower().split()), lambda s: re.findall(r"\d+(?:[.,]\d+)*", s)
    chu_trang = {u: chuan(t) for u, t in trang.items()}
    dong, bo, so = [], [], {}
    for c in cau:
        hop = [(u, t) for u, t in c["dan"] if u in chu_trang and len(t) >= 10 and chuan(t) in chu_trang[u]]
        if not hop:
            bo.append((c["chu"], "không có nguồn"))
            continue
        co = {n for _, t in hop for n in tim_so(t)}
        thieu = [n for n in tim_so(c["chu"]) if n not in co]
        if thieu:
            bo.append((c["chu"], f"số {thieu[0]} không có trong nguồn"))
            continue
        ds = dict.fromkeys(so.setdefault(u, len(so) + 1) for u, _ in hop)
        dong.append(f"{c['chu']} " + "".join(f"[{i}]" for i in ds))
    if not dong:
        return "Không đủ bằng chứng.", bo
    return "\n".join(dong) + "\n\n" + "\n".join(f"[{i}] {u}" for u, i in so.items()), bo
