KHONG = object()

def di(doc, duong):
    for k in duong.split("."):
        if not isinstance(doc, dict) or k not in doc:
            return KHONG
        doc = doc[k]
    return doc

def tim_doc(ds, dieu_kien):
    def khop(doc, duong, can):
        v = di(doc, duong)
        return v is not KHONG and (v == can or (isinstance(v, list) and can in v))

    return [d for d in ds if all(khop(d, p, v) for p, v in dieu_kien.items())]
