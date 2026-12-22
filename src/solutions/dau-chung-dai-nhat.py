def dau_chung(ds):
    ra = ""
    for cot in zip(*ds):
        if len(set(cot)) > 1:
            break
        ra += cot[0]
    return ra
