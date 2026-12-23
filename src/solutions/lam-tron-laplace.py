def lam_tron(dem, tu_dien, alpha):
    mau = sum(dem.values()) + alpha * len(tu_dien)  #: Mẫu số cũng phải cộng tương ứng, để tổng xác suất vẫn bằng 1.
    return {t: (dem.get(t, 0) + alpha) / mau for t in tu_dien}  #: Cộng thêm `alpha` cho mọi từ. Không có nó thì một từ chưa gặp có xác suất 0 và xóa sạch cả tích.
