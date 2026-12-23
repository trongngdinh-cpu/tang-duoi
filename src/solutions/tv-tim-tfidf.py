from sklearn.feature_extraction.text import TfidfVectorizer
def tao_tim(ds):
    v = TfidfVectorizer()
    B = v.fit_transform(ds)  #: Lập chỉ mục đúng một lần. `B` là ma trận thưa: hầu hết các ô bằng 0 nên chỉ cất ô khác 0.
    def tim(cau, k=3):
        diem = (B @ v.transform([cau]).T).toarray().ravel()  #: Dùng `transform`, không `fit` lại, để câu hỏi được đo bằng đúng từ điển và IDF của kho. Mỗi hàng đã dài đúng 1 nên tích này chính là cosine.
        xep = sorted((i for i in range(len(ds)) if diem[i] > 0), key=lambda i: (-diem[i], i))
        return [(i, round(float(diem[i]), 3)) for i in xep[:k]]
    return tim  #: Hàm con mang theo `v` và `B`. Người gọi chỉ thấy một hàm tìm.
