def chia(can, banh):
    can, vui = sorted(can), 0
    for b in sorted(banh):
        if vui < len(can) and can[vui] <= b:
            vui += 1
    return vui
