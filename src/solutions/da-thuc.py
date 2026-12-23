def dao_ham(he_so):
    return [n * a for n, a in enumerate(he_so)][1:] or [0]  #: Số hạng `a·xⁿ` thành `n·a·xⁿ⁻¹`. Bỏ phần tử đầu vì hằng số có đạo hàm bằng 0.
