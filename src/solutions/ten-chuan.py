def chuan(ten):
    ten = ten.lower().replace("_", "-").replace(".", "-")
    return "-".join(p for p in ten.split("-") if p)  #: Cắt ra rồi bỏ mảnh rỗng, nên `a--b` hay dấu gạch ở hai đầu đều gọn lại thành một gạch.
