def lam_tron(dem, tu_dien, alpha):
    mau = sum(dem.values()) + alpha * len(tu_dien)
    return {t: (dem.get(t, 0) + alpha) / mau for t in tu_dien}
