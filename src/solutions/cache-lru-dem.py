def dem_truot(doc, dong, cho):
    cache, truot = {}, 0  #: Dùng dict vì dict nhớ **thứ tự thêm vào**: cái đầu tiên là cái lâu nhất chưa dùng.
    for a in doc:
        d = a // dong  #: Địa chỉ `a` nằm trong dòng thứ mấy. Cả một dòng được mang về cùng lúc.
        if d in cache:  #: Trúng.
            del cache[d]  #: Xóa đi để lát nữa thêm lại ở cuối, tức là đánh dấu "vừa mới dùng".
        else:
            truot += 1  #: Trượt.
            if len(cache) == cho:  #: Đầy thì phải bỏ một dòng.
                del cache[next(iter(cache))]  #: `iter(cache)` đi từ key cũ nhất, `next` lấy đúng cái đầu.
        cache[d] = True  #: Dù trúng hay trượt, dòng này giờ là mới nhất.
    return truot
