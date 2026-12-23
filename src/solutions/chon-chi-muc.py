def uoc(n, d, k, p, cau_moi_giay):
    het, ivf = n * d * cau_moi_giay, int((k + p * n / k) * d * cau_moi_giay)  #: Quét hết thì so với cả n vector. IVF chỉ so với k tâm, rồi với các vector trong p ô.
    return {"ram": round(n * d * 4 / 1e9, 2), "so_het": het, "ivf": ivf, "nhanh": round(het / ivf, 1)}
