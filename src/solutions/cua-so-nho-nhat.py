def ngan_nhat(s, t):
    can = {}
    for c in t:
        can[c] = can.get(c, 0) + 1
    thieu, trai, tot = len(t), 0, ""
    for phai, c in enumerate(s):
        if can.get(c, 0) > 0:
            thieu -= 1
        can[c] = can.get(c, 0) - 1
        while thieu == 0:
            if not tot or phai - trai + 1 < len(tot):
                tot = s[trai:phai + 1]
            can[s[trai]] += 1
            if can[s[trai]] > 0:
                thieu += 1
            trai += 1
    return tot
