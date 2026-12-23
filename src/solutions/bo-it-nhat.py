def bo_it(ds):
    giu, het = 0, float("-inf")
    for a, b in sorted(ds, key=lambda k: k[1]):  #: Xếp theo giờ **kết thúc**. Cuộc họp xong sớm nhất chừa nhiều chỗ nhất cho phần còn lại.
        if a >= het:
            giu, het = giu + 1, b
    return len(ds) - giu  #: Giữ được nhiều nhất bao nhiêu thì bỏ ít nhất bấy nhiêu.
