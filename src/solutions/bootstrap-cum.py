import math
import random
import statistics

def khoang(diem, cum, lan=2000, hat=0):
    nhom = {}
    for d, c in zip(diem, cum):
        t = nhom.setdefault(c, [0, 0])
        t[0] += d
        t[1] += 1
    ds, m, n = list(nhom.values()), len(nhom), len(diem)
    if m < 2:
        raise ValueError("cần ít nhất 2 cụm")
    rng, tb = random.Random(hat), []
    for _ in range(lan):
        chon = [ds[i] for i in rng.choices(range(m), k=m)]  #: Bốc cả **cụm**, không bốc từng câu. Mười câu cùng một tài liệu không phải là mười bằng chứng độc lập.
        tb.append(sum(x[0] for x in chon) / sum(x[1] for x in chon))
    tb.sort()
    duoi, tren = tb[int(0.025 * lan)], tb[int(0.975 * lan) - 1]
    rong = 2 * 1.96 * statistics.stdev(diem) / math.sqrt(n)
    return round(sum(diem) / n, 3), round(duoi, 3), round(tren, 3), round((tren - duoi) / rong, 3) if rong else 1.0  #: Con số cuối: khoảng này rộng gấp mấy lần cách tính ngây thơ.
