def dang_choi(kha_nang):
    if abs(sum(p for p, _ in kha_nang) - 1) > 1e-9:  #: So hai số thực thì phải cho phép lệch một chút.
        raise ValueError("các xác suất phải cộng lại bằng 1")
    tb = sum(p * x for p, x in kha_nang)  #: Kết quả trung bình nếu chơi rất nhiều lần.
    return tb, sum(p * (x - tb) ** 2 for p, x in kha_nang)  #: Phương sai cho biết mỗi lần chơi lệch khỏi trung bình bao nhiêu. Hai trò cùng kỳ vọng có thể rủi ro rất khác nhau.
