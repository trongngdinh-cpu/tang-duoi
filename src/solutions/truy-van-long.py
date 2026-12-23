KHONG = object()  #: Một object riêng để báo "không có trường này", vì trường có thể tồn tại mà giá trị là `None`.

def di(doc, duong):
    for k in duong.split("."):
        if not isinstance(doc, dict) or k not in doc:  #: Đường dẫn đi vào chỗ không phải dict thì dừng, đừng để lỗi nổ.
            return KHONG
        doc = doc[k]
    return doc

def tim_doc(ds, dieu_kien):
    def khop(doc, duong, can):
        v = di(doc, duong)
        return v is not KHONG and (v == can or (isinstance(v, list) and can in v))  #: Trường là list thì chỉ cần một phần tử khớp. MongoDB cũng hiểu như vậy.

    return [d for d in ds if all(khop(d, p, v) for p, v in dieu_kien.items())]
