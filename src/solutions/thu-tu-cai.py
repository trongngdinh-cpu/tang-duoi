def thu_tu(can):
    da_cai = []
    while len(da_cai) < len(can):
        duoc = [p for p in can if p not in da_cai and all(q in da_cai for q in can[p])]
        if not duoc:
            return None
        da_cai.append(min(duoc))
    return da_cai
