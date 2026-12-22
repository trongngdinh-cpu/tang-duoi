import math

def log(p):
    return math.log(p) if p > 0 else -math.inf

def cap_nhat(prior, likelihood, bang_chung):
    diem = {g: log(p) + sum(log(likelihood[g][q]) for q in bang_chung) for g, p in prior.items()}
    cao = max(diem.values())
    if cao == -math.inf:
        raise ValueError("bằng chứng loại hết mọi giả thuyết")
    e = {g: math.exp(s - cao) for g, s in diem.items()}
    tong = sum(e.values())
    return {g: v / tong for g, v in e.items()}
