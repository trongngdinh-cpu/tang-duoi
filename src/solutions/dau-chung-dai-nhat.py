def dau_chung(ds):
    ra = ""
    for cot in zip(*ds):  #: `zip(*ds)` cho ra từng cột: mọi chữ thứ nhất, rồi mọi chữ thứ hai. Nó tự dừng ở từ ngắn nhất.
        if len(set(cot)) > 1:  #: Set có nhiều hơn một phần tử nghĩa là cột này có chữ khác nhau.
            break
        ra += cot[0]
    return ra
