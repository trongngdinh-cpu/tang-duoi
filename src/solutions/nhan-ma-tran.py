def nhan(A, B):
    if len(A[0]) != len(B):  #: Số cột của A phải bằng số hàng của B.
        raise ValueError(f"không nhân được ({len(A)}, {len(A[0])}) với ({len(B)}, {len(B[0])})")  #: Báo rõ hai shape. Lời báo lỗi tốt tiết kiệm cho bạn cả buổi.
    return [[sum(x * y for x, y in zip(hang, cot)) for cot in zip(*B)] for hang in A]  #: Đọc từ ngoài vào: với mỗi hàng của A, với mỗi cột của B, tính một dot product. `zip(*B)` lật B lại, biến cột thành hàng để đi qua cho dễ.
