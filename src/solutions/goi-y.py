def goi_y(tu_dien, go, k):
    khop = [t for t in tu_dien if t.startswith(go)]
    return sorted(khop, key=lambda t: (-tu_dien[t], t))[:k]
