import numpy as np
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline
def hoc(cau, nhan, k=3):
    m = make_pipeline(CountVectorizer(), MultinomialNB(alpha=1)).fit(cau, nhan)  #: `CountVectorizer` lập từ điển và đếm, `MultinomialNB` làm phần cộng log bạn đã tự viết.
    tu, bang = m[0].get_feature_names_out(), m[-1].feature_log_prob_  #: `m[0]`, `m[-1]` lấy từng bước trong gói. Tên kết thúc bằng gạch dưới là thứ có được sau khi `fit`.
    dac_trung = {}
    for i, c in enumerate(m[-1].classes_):
        hieu = bang[i] - bang[1 - i]  #: Log trừ log là so **tỉ lệ**: từ này hay gặp ở bên đây gấp mấy lần bên kia. Từ phổ biến ở cả hai bên thì hiệu gần 0.
        dac_trung[c.item() if hasattr(c, "item") else c] = [str(tu[j]) for j in np.argsort(-hieu.round(9), kind="stable")[:k]]
    return m, dac_trung
