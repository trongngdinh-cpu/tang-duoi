def chon(index, bang, khoang):
    def dung(cot):
        n = 0
        for c in cot:
            if c in bang:
                n += 1
            else:
                return n + (c == khoang)
        return n

    ung = [t for t in index if dung(index[t])]
    return min(ung, key=lambda t: (-dung(index[t]), len(index[t]), t), default=None)
