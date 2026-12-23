from math import comb

def on_dinh(chay, k=3):
    if any(not v for v in chay.values()):  #: Việc chưa chạy lần nào thì không có gì để tính, phải báo.
        raise ValueError("có việc chưa chạy lần nào")
    tb = lambda x: round(sum(x) / len(x), 3) if x else None
    tl = {i: sum(map(bool, v)) / len(v) for i, v in chay.items()}  #: Tỉ lệ xong của từng việc.
    du = [(sum(map(bool, v)), len(v)) for v in chay.values() if len(v) >= k]  #: Chỉ những việc chạy đủ `k` lần mới tính được pass^k.
    return {"mot": tb(list(tl.values())), "mot_trong_k": tb([1 - comb(n - c, k) / comb(n, k) for c, n in du]),  #: Tính cho **từng việc** rồi mới lấy trung bình, không gộp mọi lần chạy lại.
            "ca_k": tb([comb(c, k) / comb(n, k) for c, n in du]),  #: Mọi cách bốc k lần, bao nhiêu phần là toàn xong.
            "that_thuong": sorted((i for i, p in tl.items() if 0.2 <= p <= 0.8), key=lambda i: (round(abs(tl[i] - 0.5), 9), i)),  #: Những việc lúc được lúc không, xếp việc gần 50% nhất lên đầu.
            "luon_hong": sorted(i for i, p in tl.items() if p == 0)}
