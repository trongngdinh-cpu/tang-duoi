from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import GridSearchCV
def tim(X, y, luoi, hat=0):
    g = GridSearchCV(RandomForestClassifier(n_estimators=15, random_state=hat), luoi, cv=3, scoring="f1").fit(X, y)  #: Thử mọi tổ hợp trong lưới, mỗi tổ hợp 3 lần. Lưới 3 tham số × 4 giá trị đã là 64 × 3 = 192 lần train.
    return g.best_params_, g.best_score_, g.best_estimator_  #: `best_score_` là con số cao nhất trong nhiều lần thử nên thường hơi đẹp hơn sự thật. Điểm để báo cáo phải đo trên tập test riêng.
