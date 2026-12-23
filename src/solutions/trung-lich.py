def dung_nhau(a, b):
    return a[0] < b[1] and b[0] < a[1]  #: Hai cuộc hẹn chỉ **không** đụng khi cuộc này xong trước lúc cuộc kia bắt đầu. Lấy ngược câu đó lại là ra dòng này. Dùng `<` chứ không `<=`, vì nối đuôi nhau thì không tính là đụng.
