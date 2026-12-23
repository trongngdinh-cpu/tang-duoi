import math

def can_sua(loss, y, F):
    if loss == "binh_phuong":
        return y - F  #: Bình phương: sửa đúng bằng phần còn thiếu.
    if loss == "tuyet_doi":
        return (y > F) - (y < F)  #: Trị tuyệt đối: chỉ nói cần tăng hay giảm, nên điểm lạ không kéo được cả mô hình.
    if loss == "logistic":
        return y - 1 / (1 + math.exp(-F))  #: Logistic: nhãn trừ xác suất. Cả ba đều là gradient đổi dấu, và cây kế tiếp học đoán đúng con số này.
    raise ValueError(f"không có loss {loss}")
