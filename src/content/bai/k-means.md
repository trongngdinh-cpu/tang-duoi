---
title: K-means và phân cụm
phase: 5
order: 17
summary: Không có nhãn, chỉ có các điểm. Gom chúng thành nhóm, và biết khi nào các nhóm đó là bịa.
pattern: gán rồi cập nhật, lặp tới khi yên
needs: [knn]
mainTask: k-means
lab:
  id: k-means
  title: Tâm cụm đi tìm chỗ đứng
  text: Mỗi điểm chọn tâm gần nhất, mỗi tâm dời về giữa các điểm của mình.
videos:
  - "4b5d3muPQmA | StatQuest, K-means clustering | StatQuest with Josh Starmer | Cả video | Từng bước gán và dời tâm, và cách chọn số cụm. | Vì sao phải chạy nhiều lần từ các chỗ bắt đầu khác nhau?"
sources:
  - "scikit-learn, Clustering | https://scikit-learn.org/stable/modules/clustering.html | So sánh các thuật toán phân cụm trên nhiều hình dạng dữ liệu"
  - "k-means++, The Advantages of Careful Seeding | https://theory.stanford.edu/~sergei/papers/kMeansPP-soda.pdf | Cách chọn tâm ban đầu"
---

# 1. Đặt ba trạm phát nước
> Lễ hội đông người đứng rải rác. Đặt ba trạm ở đâu để ai cũng đi ít nhất?

:::hoi doan-1 tay
Đặt bừa ba trạm rồi, bước cải thiện tự nhiên nhất là gì?
- [x] Xem ai đang tới trạm nào, rồi dời mỗi trạm về giữa đám người của nó :: Dời xong thì có người đổi trạm, lại dời tiếp. Lặp tới khi không ai đổi nữa. Đó là k-means.
- [ ] Đặt cả ba trạm chụm lại ở chính giữa sân, để không ai phải đi quá xa :: Ba trạm cùng chỗ thì như một trạm.
- [ ] Hỏi từng người thích trạm nào :: Không cần hỏi, khoảng cách đã trả lời.
:::

:::hoi nhac-1 tay
Nhắc bài Hàm loss và Phân phối. Con số nào làm tổng bình phương khoảng cách tới một đám điểm nhỏ nhất?
- [x] Trung bình :: Vì vậy tâm cụm là trung bình, và thuật toán tên là k-**means**.
- [ ] Trung vị :: Trung vị làm tổng khoảng cách tuyệt đối nhỏ nhất.
- [ ] Điểm lớn nhất :: Không liên quan.
:::

# 2. Xếp tủ sách không có nhãn
> Một trăm quyển sách lạ, không biết ngôn ngữ, không biết thể loại.

Bạn vẫn xếp được: dày với dày, mỏng với mỏng, bìa giống nhau để cạnh nhau. Các chồng sách có ý nghĩa gì thì **người** phải mở ra xem.

Phân cụm luôn trả về các cụm, kể cả khi dữ liệu không có cụm nào. Nó không tự biết mình đang bịa.

# 3. Hai bước lặp lại
> Mỗi bước đều làm tổng bình phương nhỏ đi, nên chắc chắn sẽ dừng.

$$
J = \sum_{i=1}^{n} \|x_i - \mu_{c_i}\|^2
$$

1. **Gán**: mỗi điểm vào tâm gần nhất. $J$ giảm hoặc giữ nguyên.
2. **Dời**: mỗi tâm về trung bình các điểm của nó. $J$ giảm hoặc giữ nguyên.

Dừng ở một đáy, nhưng có thể là **đáy xấu**. Hai cách chữa: chạy nhiều lần lấy lần có $J$ nhỏ nhất, và **k-means++**: tâm đầu chọn ngẫu nhiên, mỗi tâm sau chọn với xác suất tỉ lệ bình phương khoảng cách tới tâm gần nhất, để các tâm rải đều.

**Chọn k**: $J$ luôn giảm khi tăng $k$, nên không lấy $k$ làm $J$ nhỏ nhất được. Dùng:

- **Khuỷu tay**: chỗ $J$ bắt đầu giảm chậm hẳn.
- **Silhouette**: với mỗi điểm, $a$ là khoảng cách trung bình tới các điểm cùng cụm, $b$ là tới cụm gần thứ nhì. $s = \dfrac{b - a}{\max(a, b)}$, gần 1 là tốt, âm là nằm nhầm cụm.
- Tốt nhất: hỏi các cụm dùng để **làm gì**.

**Hạn chế**: thích cụm tròn, to bằng nhau. Cụm hình dài, hình trăng khuyết, hoặc có nhiễu thì dùng DBSCAN hay HDBSCAN.

:::hoi vi-sao tay
Hai nhóm hình trăng khuyết ôm nhau. K-means với k = 2 cho kết quả gì?
- [ ] Đúng hai hình trăng khuyết :: K-means không biết gì về hình dạng.
- [x] Cắt ngang cả hai bằng một đường thẳng :: Ranh giới giữa hai tâm luôn là đường trung trực. Cụm có hình dạng lạ thì phải dùng cách dựa trên mật độ.
- [ ] Báo lỗi :: Nó luôn trả về một kết quả trông bình thường.
:::

# 4. Gán rồi dời
> Dấu cộng là tâm cụm.

## Tính tay một lần

Sáu điểm trên một đường: 1, 2, 3, 10, 11, 12. Lấy $k = 2$, hai tâm ban đầu ở 1 và 2.

| Vòng | Cụm của tâm trái | Cụm của tâm phải | Tâm mới |
|---|---|---|---|
| 1 | 1 | 2, 3, 10, 11, 12 | 1 và 7,6 |
| 2 | 1, 2, 3 | 10, 11, 12 | 2 và 11 |
| 3 | 1, 2, 3 | 10, 11, 12 | không đổi, dừng |

Ở vòng 2, điểm 3 cách 1 hai bước và cách 7,6 bốn bước rưỡi, nên nó đổi cụm. Dù bắt đầu rất tệ, chỉ cần hai vòng là tới nơi. Nhưng không phải lúc nào cũng may như vậy, nhất là khi có nhiều cụm.

**Vì sao chắc chắn dừng?** Mỗi bước làm $J$ giảm hoặc giữ nguyên, và số cách chia điểm vào cụm là hữu hạn. Không thể giảm mãi.


:::thuat khoa=k-means
## K-means
goi: gom(diem, tam)
nhap: diem = [[1, 1], [1.5, 2], [1, 2.5], [2, 1.5], [6, 5], [7, 5.5], [6.5, 6], [7, 1], [7.5, 1.5], [6.5, 1.8]] :: Các điểm
nhap: tam = [[1, 5], [4, 3], [5, 1]] :: Tâm ban đầu
mau: Bắt đầu xấu | tam=[[1, 1], [1.5, 2], [7, 3]]
mau: Hai cụm | tam=[[0, 0], [5, 5]]
kiem: 2 <= len(diem) <= 16 and 1 <= len(tam) <= 4 and all(len(p) == 2 for p in list(diem) + list(tam)) and max(abs(v) for p in list(diem) + list(tam) for v in p) <= 9 :: Tối đa 16 điểm, 4 tâm, tọa độ tới 9.
ve: diem [[*p, f"cụm {c}"] if c is not None else [*p, "chưa gán"] for p, c in zip(diem, cum)] | tam=tam | doan=[[*p, *tam[c]] for p, c in zip(diem, cum) if c is not None] | khung=[0, 8.5, 0, 7] | ten=Các điểm và tâm của chúng
ve: duong {"J": J_qua} | ten=Tổng bình phương khoảng cách
bien: vong, doi, J
---
#%%
def gom(diem, tam):
    tam, cum, J_qua, J, doi, vong = [list(t) for t in tam], [None] * len(diem), [], None, None, 0
    kc = lambda p, t: (p[0] - t[0]) ** 2 + (p[1] - t[1]) ** 2
    while doi != 0 and vong < 15:  #= Lặp cho tới khi không điểm nào đổi cụm
        vong += 1
        moi = [min(range(len(tam)), key=lambda k: kc(p, tam[k])) for p in diem]
        doi = sum(a != b for a, b in zip(moi, cum))
        cum = moi  #= Gán: mỗi điểm chọn tâm gần nhất  #: Vòng {vong}, gán: {doi} điểm đổi cụm.
        J = round(sum(kc(p, tam[c]) for p, c in zip(diem, cum)), 2)
        J_qua.append(J)
        for k in range(len(tam)):
            nhom = [p for p, c in zip(diem, cum) if c == k]
            if nhom:
                tam[k] = [round(sum(p[0] for p in nhom) / len(nhom), 2), round(sum(p[1] for p in nhom) / len(nhom), 2)]
        J = round(sum(kc(p, tam[c]) for p, c in zip(diem, cum)), 2)  #= Dời: mỗi tâm về trung bình các điểm của nó  #: Vòng {vong}, dời tâm về giữa cụm. J còn {J}.
    return J  #: Không điểm nào đổi cụm nữa, dừng. J = {J}.
:::

Mẫu "Bắt đầu xấu": dừng ở một đáy xấu, hai tâm chia nhau một cụm còn một tâm ôm hai cụm.

# 5. Tự code: k-means++
> Chọn chỗ bắt đầu khéo, chạy nhiều lần, giữ lần tốt nhất.

:::code k-means
:::

# 6. Trong AI: gom câu hỏi của người dùng
> Hàng nghìn câu hỏi gửi vào chatbot, họ đang hỏi về cái gì?

:::chay gom_cau_hoi.py
import numpy as np
from sklearn.cluster import KMeans
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import silhouette_score
cau = [  #: Không có nhãn nào cả. Máy phải tự tìm ra các nhóm.
    "quên mật khẩu rồi", "đổi mật khẩu ở đâu", "mật khẩu không đúng", "đăng nhập bị báo sai mật khẩu",
    "bao giờ giao hàng", "giao hàng mất mấy ngày", "hàng giao chậm quá", "đơn hàng chưa giao",
    "hoàn tiền thế nào", "bao lâu thì được hoàn tiền", "tiền hoàn về thẻ chưa", "muốn hoàn tiền đơn này",
]
V = TfidfVectorizer().fit(cau)
X = V.transform(cau).toarray()  #: Mỗi câu thành một vector, mỗi từ một chiều.
for k in (2, 3, 4, 6):
    m = KMeans(k, n_init=10, random_state=0).fit(X)  #: `n_init=10`: chạy 10 lần từ 10 chỗ bắt đầu khác nhau, giữ lần tốt nhất.
    print(f"k={k}: J {m.inertia_:.2f}, silhouette {silhouette_score(X, m.labels_):.3f}")  #: J luôn giảm khi tăng k, nên không dùng để chọn k được. Silhouette thì có đỉnh.
m = KMeans(3, n_init=10, random_state=0).fit(X)
tu = np.array(V.get_feature_names_out())
for c in range(3):
    noi_bat = tu[np.argsort(-m.cluster_centers_[c])[:3]]  #: Tâm cụm cũng là một vector trên các từ. Chiều nào lớn thì từ đó đặc trưng cho cụm.
    vi_du = cau[int(np.flatnonzero(m.labels_ == c)[0])]  #: Câu đầu tiên thuộc cụm này.
    print("cụm", c, "| từ nổi bật:", ", ".join(noi_bat), "| ví dụ:", vi_du)
:::

Với dữ liệu thật, hãy dùng embedding thay cho đếm từ, rồi nhờ LLM đọc vài câu mỗi cụm để đặt tên.

# 7. Lỗi hay gặp
> Có cụm chưa chắc là có ý nghĩa.

:::hoi loi-1 tay
Chạy k-means với k = 5 trên dữ liệu ngẫu nhiên hoàn toàn. Kết quả?
- [ ] Báo không tìm thấy cụm :: Không có thông báo như vậy.
- [x] Vẫn ra 5 cụm trông gọn gàng :: Nó chia đều không gian. Kiểm tra bằng silhouette, chạy lại với hạt giống khác xem cụm có ổn định không, và so với dữ liệu xáo trộn.
- [ ] Một cụm duy nhất :: Bạn bảo 5 thì nó ra 5.
:::

:::hoi loi-2 tay
Phân cụm khách hàng theo (tuổi, thu nhập tính bằng đồng). Các cụm chỉ khác nhau về thu nhập. Vì sao?
- [ ] Tuổi không quan trọng :: Chưa biết được, vì tuổi chưa hề có tiếng nói.
- [x] Chưa chuẩn hóa :: Chênh 1 triệu đồng lấn át chênh 40 tuổi. Giống hệt lỗi ở KNN và SVM.
- [ ] k quá nhỏ :: Tăng k thì vẫn chỉ chia theo thu nhập.
:::

# 8. Bài tập
> Bài cuối là một thuật toán phân cụm khác, đi bằng BFS.

:::baitap silhouette nen-mau tv-chon-k dbscan
:::

# 9. Kiểm tra
> Nhớ ba trạm phát nước.

:::giaithich giai-thich
K-means hoạt động thế nào? Khi nào không nên dùng?
- Chọn k tâm, gán mỗi điểm vào tâm gần nhất, dời tâm về trung bình các điểm của nó, lặp lại.
- Mỗi bước đều giảm tổng bình phương khoảng cách nên chắc chắn dừng.
- Có thể dừng ở đáy xấu nên cần chạy nhiều lần và chọn tâm đầu cho khéo.
- Không hợp khi cụm có hình dạng dài, cong, kích cỡ rất khác nhau, hoặc có nhiều nhiễu.
:::

:::hoi kt-1 tay
k bằng đúng số điểm thì J bằng bao nhiêu?
- [x] 0 :: Mỗi điểm là một tâm. Vì vậy không thể chọn k bằng cách tìm J nhỏ nhất.
- [ ] Lớn nhất :: J lớn nhất khi k = 1.
- [ ] Không xác định :: Tính được bình thường.
:::
