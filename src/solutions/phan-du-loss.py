import math

def can_sua(loss, y, F):
    if loss == "binh_phuong":
        return y - F
    if loss == "tuyet_doi":
        return (y > F) - (y < F)
    if loss == "logistic":
        return y - 1 / (1 + math.exp(-F))
    raise ValueError(f"không có loss {loss}")
