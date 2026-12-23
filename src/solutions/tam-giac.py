def loai(a, b, c):
    a, b, c = sorted([a, b, c])  #: Xếp tăng dần trước. Từ đây `c` chắc chắn là cạnh dài nhất, nên các câu dưới chỉ phải so một lần.
    if a + b <= c:  #: Hai cạnh ngắn cộng lại mà không dài hơn cạnh dài nhất thì không khép được. Các cặp khác tự động đúng.
        return "không phải"
    if a == c:  #: Đã xếp rồi: nhỏ nhất bằng lớn nhất thì cả ba bằng nhau. Phải hỏi trước "cân", vì tam giác đều cũng qua được câu hỏi của "cân".
        return "đều"
    if a == b or b == c:
        return "cân"
    return "thường"
