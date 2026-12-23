def chia(can, banh):
    can, vui = sorted(can), 0
    for b in sorted(banh):  #: Bánh nhỏ trước, trẻ dễ tính trước. Bánh vừa đủ cho trẻ dễ nhất thì đưa ngay, để dành bánh to cho trẻ khó hơn.
        if vui < len(can) and can[vui] <= b:
            vui += 1
    return vui
