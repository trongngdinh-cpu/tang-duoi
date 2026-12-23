from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
def tao(C=1.0):
    return make_pipeline(StandardScaler(), LogisticRegression(C=C, max_iter=1000))  #: Hai bước thành một mô hình. Đưa cả gói này vào cross-validation thì ở mỗi phần, scaler tự học lại từ đúng phần train của lượt đó.
