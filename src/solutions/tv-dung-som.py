from sklearn.ensemble import HistGradientBoostingClassifier
def hoc(X, y, hat=0):
    m = HistGradientBoostingClassifier(learning_rate=0.1, max_iter=300, early_stopping=True, validation_fraction=0.2, n_iter_no_change=10, random_state=hat).fit(X, y)  #: 300 là trần. Loss val không khá hơn trong 10 vòng thì dừng, nên số cây do dữ liệu quyết định chứ không phải do bạn đoán.
    return m, m.n_iter_  #: `n_iter_` là số cây thật sự đã dùng. Nó chạm đúng 300 thì nên nâng trần lên.
