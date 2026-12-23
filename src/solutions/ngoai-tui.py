def bo_lai(n):
    return (1 - 1 / n) ** n  #: Xác suất một mẫu không được bốc trong cả n lần. n lớn thì tiến về 1/e, khoảng 37%, và chỗ đó dùng làm tập kiểm tra miễn phí.
