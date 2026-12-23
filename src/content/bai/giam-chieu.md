---
title: PCA, t-SNE và giảm chiều
phase: 5
order: 18
summary: Ép dữ liệu hàng trăm chiều xuống vài chiều để nhìn, để nén, để bắt bất thường. Và những điều hình vẽ nói dối.
pattern: giữ hướng quan trọng, bỏ phần thừa
needs: [tri-rieng, k-means]
mainTask: chon-so-chieu
lab:
  id: giam-chieu
  title: Chiếu xuống một đường thẳng
  text: Xoay trục, xem bóng của các điểm trải rộng hay chụm lại.
videos:
  - "FgakZw6K1QQ | StatQuest, Principal Component Analysis (PCA), Step-by-Step | StatQuest with Josh Starmer | Từ phần scree plot | Đọc biểu đồ phương sai để chọn số chiều. | Khi nào biểu đồ hai chiều của PCA không đáng tin?"
sources:
  - "scikit-learn, Decomposition | https://scikit-learn.org/stable/modules/decomposition.html | PCA và các biến thể"
  - "How to Use t-SNE Effectively | https://distill.pub/2016/misread-tsne/ | Những cách hiểu nhầm hình t-SNE, có minh họa tương tác"
---

# 1. Bóng của con mèo
> Con mèo có ba chiều, cái bóng trên tường có hai chiều.

:::hoi doan-1 tay
Chiếu đèn từ hướng nào thì cái bóng còn nhận ra là con mèo?
- [x] Từ bên hông :: Bóng trải rộng nhất, giữ được nhiều hình dáng nhất. PCA tìm đúng hướng chiếu đó cho dữ liệu.
- [ ] Từ trên đỉnh đầu :: Bóng chỉ là một cục tròn.
- [ ] Hướng nào cũng vậy :: Thử với cái đĩa: có hướng ra hình tròn, có hướng ra một vạch.
:::

:::hoi nhac-1 tay
Nhắc bài Trị riêng. Trị riêng của ma trận hiệp phương sai cho biết gì?
- [x] Dữ liệu trải rộng bao nhiêu theo hướng đó :: Chia cho tổng thì ra tỉ lệ thông tin giữ được.
- [ ] Số chiều nên giữ lại sau khi nén dữ liệu :: Số chiều là số lượng trị riêng.
- [ ] Tâm của dữ liệu :: Tâm là trung bình.
:::

# 2. Tóm tắt một quyển sách
> Giữ ba ý chính, bỏ ba trăm trang chi tiết.

Tóm tắt tốt thì người đọc dựng lại được gần đúng cả quyển. **Sai số khi dựng lại** cho biết đã bỏ mất bao nhiêu.

Và một quyển sách khác hẳn thể loại sẽ dựng lại rất tệ từ bộ khung đó. Mẹo này dùng để **bắt bất thường**.

# 3. Ba việc và ba cảnh báo
> Hiểu rõ đang dùng để làm gì.

## Tính tay một lần

Bốn điểm hai chiều: (1, 1), (2, 2), (3, 3), (4, 4,2). Gần như nằm trên một đường chéo.

Chiếu xuống trục ngang: bóng là 1, 2, 3, 4. Chiếu xuống **đường chéo**: bóng là khoảng 1,41 / 2,83 / 4,24 / 5,80. Trải rộng hơn, tức là giữ được nhiều khác biệt hơn.

Cất một con số (vị trí trên đường chéo) thay cho hai con số. Dựng lại điểm cuối ra khoảng (4,1; 4,1) thay vì (4; 4,2), lệch chừng 0,14. Bỏ đi nửa dữ liệu mà gần như không mất gì, vì hai cột vốn nói cùng một chuyện.

PCA tự tìm ra đường chéo đó, và khi có 100 cột thì tìm ra vài hướng quan trọng nhất trong 100 chiều.


**PCA** (Phase 4): xoay trục rồi giữ $k$ trục trải rộng nhất. Tuyến tính, nhanh, đảo ngược được, trục có ý nghĩa.

1. **Nén**: chọn $k$ nhỏ nhất giữ được 95% phương sai.
2. **Khử nhiễu**: chiếu xuống rồi dựng lại, phần nhiễu nằm ở các trục bị bỏ.
3. **Bắt bất thường**: điểm có sai số dựng lại lớn là điểm lạ.

**t-SNE và UMAP**: chỉ để **nhìn**. Chúng cố giữ hàng xóm gần nhau, bẻ cong mọi thứ còn lại. Ba điều hình vẽ **không** nói:

- Cụm to hay nhỏ không phản ánh độ rộng thật.
- Khoảng cách giữa hai cụm gần như vô nghĩa.
- Dữ liệu ngẫu nhiên cũng có thể trông như có cụm khi `perplexity` nhỏ.

Đừng phân cụm trên tọa độ t-SNE. Phân cụm ở không gian gốc hoặc sau PCA, rồi mới dùng t-SNE để vẽ.

:::hoi vi-sao tay
Vì sao phải `fit` PCA chỉ trên tập train?
- [ ] Để chạy nhanh hơn, vì tập train nhỏ hơn cả tập dữ liệu :: Tốc độ không phải lý do.
- [x] PCA cũng học từ dữ liệu, fit trên toàn bộ là rò rỉ :: Giống hệt chuẩn hóa. Đưa nó vào Pipeline.
- [ ] Vì PCA cần nhãn :: PCA không dùng nhãn.
:::

# 4. Xoay trục tìm cái bóng rộng nhất
> Nhìn phương sai của bóng khi trục quay.

:::thuat
## Quay trục chiếu
goi: quay(diem)
nhap: diem = [[1, 1.2], [2, 1.8], [3, 3.3], [4, 3.7], [5, 5.4], [2.5, 2], [3.5, 4]] :: Các điểm
mau: Trải theo chiều dọc | diem=[[3, 0.5], [3.2, 2], [2.8, 3.5], [3.1, 5], [2.9, 6]]
mau: Tròn đều, trục nào cũng như nhau | diem=[[1, 3], [3, 1], [5, 3], [3, 5], [1.6, 1.6], [4.4, 4.4], [1.6, 4.4], [4.4, 1.6]]
kiem: 3 <= len(diem) <= 12 and all(len(p) == 2 and max(map(abs, p)) <= 7 for p in diem) :: Từ 3 tới 12 điểm, tọa độ tới 7.
ve: mui [[-3.2 * u[0], -3.2 * u[1], 3.2 * u[0], 3.2 * u[1], "trục"]] | khung=4 | diem=[[*p, 0] for p in Z] + [[*p, 1] for p in bong] | doan=[[*p, *q] for p, q in zip(Z, bong)] | ten=Đã trừ trung bình. Chấm cam là bóng trên trục
ve: duong {"phương sai của bóng": ps} | x=goc_qua | ten=Theo góc quay của trục
bien: goc, giu, tot
---
import math
#%%
def quay(diem):
    n = len(diem)
    tb = [sum(p[k] for p in diem) / n for k in (0, 1)]
    Z = [[round(p[0] - tb[0], 2), round(p[1] - tb[1], 2)] for p in diem]  #= Trừ trung bình để tâm về gốc
    tong = sum(a * a + b * b for a, b in Z) / n
    ps, goc_qua, goc, giu, tot = [], [], 0, None, (0, -1)
    for goc in range(0, 180, 15):  #= Xoay trục từng chút
        u = [round(math.cos(math.radians(goc)), 3), round(math.sin(math.radians(goc)), 3)]
        do = [a * u[0] + b * u[1] for a, b in Z]  #= Chiếu từng điểm lên trục bằng dot product
        bong = [[round(d * u[0], 2), round(d * u[1], 2)] for d in do]
        ps.append(round(sum(d * d for d in do) / n, 3))  #= Đo phương sai của bóng
        goc_qua.append(goc)
        giu = round(ps[-1] / tong, 2)
        tot = max(tot, (ps[-1], goc))  #: Trục {goc}°: phương sai của bóng {ps[-1]}, giữ được {giu:.0%}.
    goc = tot[1]
    u = [round(math.cos(math.radians(goc)), 3), round(math.sin(math.radians(goc)), 3)]
    bong = [[round((a * u[0] + b * u[1]) * u[0], 2), round((a * u[0] + b * u[1]) * u[1], 2)] for a, b in Z]  #= Trục có bóng rộng nhất là thành phần chính  #: Rộng nhất ở khoảng {goc}°, giữ {tot[0] / tong:.0%}. PCA tìm ra góc này bằng công thức, không cần thử.
    return goc
:::

# 5. Tự code: chọn số chiều
> Bao nhiêu chiều là đủ?

:::code chon-so-chieu
:::

# 6. Trong AI: bắt ảnh lạ bằng sai số dựng lại
> Mô hình chỉ học các ảnh số 1. Nó phản ứng thế nào với số khác?

:::chay bat_la.py
import numpy as np
from sklearn.datasets import load_digits
from sklearn.decomposition import PCA
X, y = load_digits(return_X_y=True)
mot = X[y == 1]  #: Chỉ lấy các ảnh số 1.
p = PCA(12).fit(mot[:120])  #: Học 12 hướng chính của **riêng số 1**. Nó chưa từng thấy số nào khác.
def sai(A):
    Z = p.transform(A)  #: Nén 64 số còn 12.
    dung_lai = p.inverse_transform(Z)  #: Rồi dựng lại từ 12 số đó.
    return ((A - dung_lai) ** 2).mean(axis=1)  #: Dựng lại tệ nghĩa là ảnh này không giống số 1.
nguong = np.percentile(sai(mot[:120]), 99)  #: Đặt ngưỡng sao cho 99% ảnh số 1 quen thuộc được coi là bình thường.
print(f"12 chiều giữ {p.explained_variance_ratio_.sum():.0%} phương sai của ảnh số 1")
print(f"số 1 mới bị báo lạ: {(sai(mot[120:]) > nguong).mean():.0%}")  #: Báo nhầm: ảnh số 1 chưa thấy mà bị coi là lạ.
for s in (0, 4, 7, 8):
    print(f"số {s} bị báo lạ:     {(sai(X[y == s]) > nguong).mean():.0%}")
:::

Không cần một ví dụ bất thường nào để train. Ý này đi xa tới autoencoder, và tới việc phát hiện đầu vào lạ cho LLM.

# 7. Lỗi hay gặp
> PCA không biết bạn định đoán cái gì.

:::hoi loi-1 tay
Giữ 95% phương sai rồi train, mô hình tệ đi hẳn. Vì sao có thể xảy ra?
- [ ] 95% luôn là quá ít. Muốn mô hình không tệ đi thì phải giữ ít nhất 99% phương sai :: Con số nào cũng có thể gặp chuyện này.
- [x] Thông tin phân biệt hai lớp nằm ở một hướng có phương sai nhỏ :: PCA không nhìn nhãn. "Trải rộng" khác với "có ích". Hãy coi số chiều là hyperparameter và chọn bằng cross-validation.
- [ ] PCA làm hỏng dữ liệu :: Nó chỉ xoay và bỏ bớt trục.
:::

:::hoi loi-2 tay
Trên hình t-SNE, cụm A cách cụm B xa hơn cụm C. Kết luận "A khác B nhiều hơn khác C" đúng không?
- [ ] Đúng, hình đã cho thấy :: t-SNE chỉ giữ quan hệ hàng xóm gần.
- [x] Không kết luận được :: Chạy lại với hạt giống hoặc perplexity khác, vị trí các cụm đổi hết. Muốn so khoảng cách thì đo ở không gian gốc.
- [ ] Đúng nếu có nhiều điểm :: Số điểm không thay đổi bản chất.
:::

# 8. Bài tập
> Bài giữa là cách làm sạch tín hiệu.

:::baitap khu-nhieu bat-thuong tv-pca chieu-ngau-nhien
:::

# 9. Kiểm tra
> Nhớ cái bóng con mèo.

:::giaithich giai-thich
PCA và t-SNE khác nhau thế nào? Khi nào dùng cái nào?
- PCA xoay trục và giữ các hướng trải rộng nhất, tuyến tính, dựng lại được.
- t-SNE giữ hàng xóm gần nhau, bẻ cong không gian, chỉ để vẽ hình.
- Dùng PCA để nén, khử nhiễu, bắt bất thường, làm bước đầu trước mô hình khác.
- Dùng t-SNE để nhìn, và không suy ra khoảng cách hay kích thước cụm từ hình.
:::

:::hoi kt-1 tay
Các tỉ lệ phương sai: 0,6 0,25 0,08 0,04 0,03. Giữ ít nhất 90% thì cần mấy chiều?
- [ ] 2 :: 0,85, chưa đủ.
- [x] 3 :: 0,93.
- [ ] 4 :: Đủ, nhưng không phải nhỏ nhất.
:::
