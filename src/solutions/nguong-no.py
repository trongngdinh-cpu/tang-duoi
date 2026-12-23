def so_phan(a, lr):
    k = 1 - 2 * a * lr  #: Mỗi bước, khoảng cách tới đáy được nhân với đúng số này.
    if k >= 0:
        return "êm"
    if k > -1:  #: Số âm: bước quá đà sang bên kia, nhưng vẫn gần đáy hơn.
        return "dao động"
    return "đứng im" if k == -1 else "nổ"  #: Lớn hơn 1 về độ lớn thì mỗi bước lại xa thêm, loss sẽ thành `nan`.
