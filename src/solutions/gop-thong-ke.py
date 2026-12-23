def gop(cac_may):
    n = sum(m[0] for m in cac_may)
    if n == 0:
        return 0, 0.0, 0.0
    tb = sum(k * m for k, m, _ in cac_may) / n  #: Máy có nhiều dữ liệu hơn thì có tiếng nói lớn hơn. Lấy trung bình của các trung bình là sai.
    return n, tb, sum(k * (v + (m - tb) ** 2) for k, m, v in cac_may) / n  #: Phương sai chung gồm phần lệch **trong** mỗi máy và phần lệch **giữa** các máy.
