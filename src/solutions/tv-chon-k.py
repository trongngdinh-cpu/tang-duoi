from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
def chon_k(X, ks, hat=0):
    nhan, diem = {}, {}
    for k in ks:
        nhan[k] = KMeans(n_clusters=k, n_init=10, random_state=hat).fit_predict(X)  #: `n_init=10` chạy từ 10 chỗ xuất phát rồi giữ lần tốt nhất, tránh rơi vào đáy xấu.
        diem[k] = round(float(silhouette_score(X, nhan[k])), 3)  #: Gần 1 là các cụm gọn và cách xa nhau. Không dùng tổng bình phương được, vì nó luôn giảm khi k tăng.
    tot = min(ks, key=lambda k: (-diem[k], k))  #: Điểm cao nhất trước, bằng nhau thì k nhỏ.
    return tot, nhan[tot], diem
