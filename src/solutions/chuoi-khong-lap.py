def dai_nhat(s):
    trong, trai, tot = set(), 0, 0
    for phai, c in enumerate(s):
        while c in trong:
            trong.remove(s[trai])
            trai += 1
        trong.add(c)
        tot = max(tot, phai - trai + 1)
    return tot
