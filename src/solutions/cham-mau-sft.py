from collections import Counter

def loc(mau, tu_choi, toi_thieu=3):
    gon = lambda s: " ".join(s.lower().split())

    def ly_do(h, d):
        t = d.split()
        if len(t) < toi_thieu:
            return "ngan"
        if any(c.lower() in d.lower() for c in tu_choi):
            return "tu choi"
        if d.strip().lower().startswith(h.strip().lower()):
            return "lap cau hoi"
        if max(Counter(zip(t, t[1:], t[2:], t[3:])).values(), default=0) >= 3:  #: Một cụm bốn từ lặp lại từ ba lần trở lên thường là câu trả lời bị kẹt vòng lặp.
            return "lap cum"

    bo, tot = Counter(), {}
    for i, (h, d) in enumerate(mau):
        if x := ly_do(h, d):
            bo[x] += 1
            continue
        k = gon(h)  #: Gộp hoa thường và khoảng trắng để nhận ra câu hỏi trùng.
        if k in tot:
            bo["trung"] += 1
            if len(d.split()) <= len(mau[tot[k]][1].split()):  #: Câu hỏi trùng nhau thì giữ câu trả lời dài hơn.
                continue
        tot[k] = i
    return [mau[i] for i in sorted(tot.values())], dict(bo)
