from statistics import mean, stdev

def ablation(chay, phan, hat):
    tat = frozenset(phan)
    du = {h: chay(tat, h) for h in hat}  #: Điểm của hệ thống đủ mọi phần, chạy với từng hạt giống.
    ra = []
    for p in phan:
        tut = [du[h] - chay(tat - {p}, h) for h in hat]  #: So trên **cùng** hạt giống, để phần may rủi triệt tiêu nhau.
        tb = float(mean(tut))
        se = stdev(tut) / len(tut) ** 0.5 if len(tut) > 1 else 0.0
        ra.append((p, tb, tb != 0 if se == 0 else abs(tb) > 2 * se))  #: Mức tụt phải lớn hơn hai lần sai số thì mới coi là thật.
    return sorted(ra, key=lambda r: -r[1])
