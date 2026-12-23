import re

def kiem(tra_loi, nguon, nguong=0.8):
    tu = lambda s: re.findall(r"\w+", s.lower())
    ra = []
    for chu, i in re.findall(r'"([^"]+)"\s*\[([^\]]+)\]', tra_loi):
        if i not in nguon:
            ra.append((i, "khong co nguon"))
            continue
        a, b = tu(chu), tu(nguon[i])
        khop = max((sum(x == y for x, y in zip(a, b[k:k + len(a)])) / len(a) for k in range(len(b) - len(a) + 1)), default=0) if a else 0
        ra.append((i, "dung" if khop == 1 else "gan dung" if khop >= nguong else "bia"))
    return ra
