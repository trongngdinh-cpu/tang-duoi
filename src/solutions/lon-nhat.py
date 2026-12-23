def lon_nhat(ds):
    if not ds:  #: List rỗng bị coi là "sai", nên `not ds` là "rỗng". Xử lý trước, nếu không `ds[0]` bên dưới sẽ báo lỗi.
        return None
    vi_tri = 0  #: Tạm coi phần tử đầu là lớn nhất. Đừng bắt đầu bằng `lon = 0`: list toàn số âm sẽ sai.
    for i, x in enumerate(ds):  #: `enumerate` đưa ra cả số thứ tự lẫn giá trị ở mỗi lượt.
        if x > ds[vi_tri]:  #: Dùng `>` chứ không phải `>=`. Bằng nhau thì không đổi, nên giữ được số đứng trước, đúng như đề bài.
            vi_tri = i  #: Chỉ cần nhớ **vị trí**. Biết vị trí thì tra ra giá trị được, ngược lại thì không.
    return ds[vi_tri], vi_tri  #: Có dấu phẩy nên trả về một tuple hai phần tử.
