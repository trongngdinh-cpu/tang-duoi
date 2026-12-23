from math import comb

def on_dinh(chay, k=3):
    if any(not v for v in chay.values()):
        raise ValueError("có việc chưa chạy lần nào")
    tb = lambda x: round(sum(x) / len(x), 3) if x else None
    tl = {i: sum(map(bool, v)) / len(v) for i, v in chay.items()}
    du = [(sum(map(bool, v)), len(v)) for v in chay.values() if len(v) >= k]
    return {"mot": tb(list(tl.values())), "mot_trong_k": tb([1 - comb(n - c, k) / comb(n, k) for c, n in du]),
            "ca_k": tb([comb(c, k) / comb(n, k) for c, n in du]),
            "that_thuong": sorted((i for i, p in tl.items() if 0.2 <= p <= 0.8), key=lambda i: (round(abs(tl[i] - 0.5), 9), i)),
            "luon_hong": sorted(i for i, p in tl.items() if p == 0)}
