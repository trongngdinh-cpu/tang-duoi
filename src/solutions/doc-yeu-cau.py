def doc(chu):
    ra = {}
    for dong in chu.split("\n"):
        dong = dong.split("#")[0].strip()
        if not dong:
            continue
        phan = [p.strip() for p in dong.split("==")]
        ra[phan[0]] = phan[1] if len(phan) > 1 else None
    return ra
