import re

def dien(mau, **gia_tri):
    for k in gia_tri:
        if "{" + k + "}" not in mau:  #: Truyền tên không có trong mẫu thường là gõ nhầm, báo ngay.
            raise KeyError(k)
    if not gia_tri:
        return mau
    return re.sub("|".join(re.escape("{" + k + "}") for k in gia_tri), lambda m: str(gia_tri[m[0][1:-1]]), mau)  #: Thay mọi chỗ trong **một lượt**. Thay lần lượt thì nội dung người dùng có chứa `{ten}` sẽ bị thay tiếp.
