from statistics import mean, stdev

def ablation(chay, phan, hat):
    tat = frozenset(phan)
    du = {h: chay(tat, h) for h in hat}
    ra = []
    for p in phan:
        tut = [du[h] - chay(tat - {p}, h) for h in hat]
        tb = float(mean(tut))
        se = stdev(tut) / len(tut) ** 0.5 if len(tut) > 1 else 0.0
        ra.append((p, tb, tb != 0 if se == 0 else abs(tb) > 2 * se))
    return sorted(ra, key=lambda r: -r[1])
