---
title: K-Nearest Neighbors
phase: 5
order: 12
summary: Không học gì cả, chỉ nhớ, rồi hỏi hàng xóm. Chính là ý tưởng đứng sau vector database và RAG.
pattern: gần nhau thì giống nhau
needs: [do-phan-lop, vector, heap]
mainTask: knn
lab:
  id: knn
  title: Hỏi k người hàng xóm
  text: Điểm mới tính khoảng cách tới mọi điểm cũ rồi cho các điểm gần nhất bỏ phiếu.
videos:
  - "HVXime0nQeI | StatQuest, K-nearest neighbors, Clearly Explained | StatQuest with Josh Starmer | Cả video, 5 phút | Ý tưởng và cách chọn k. | k quá nhỏ và k quá lớn gây ra chuyện gì?"
sources:
  - "scikit-learn, Nearest Neighbors | https://scikit-learn.org/stable/modules/neighbors.html | KNN, k-d tree, ball tree và khi nào dùng"
---

# 1. Khu phố mới
> Bạn sắp chuyển tới một căn nhà và muốn đoán khu đó có ồn không.

:::hoi doan-1 tay
Cách đoán tự nhiên nhất?
- [x] Hỏi vài nhà gần nhất :: Không cần mô hình nào cả. Gần nhau thì thường giống nhau.
- [ ] Hỏi cả thành phố rồi lấy trung bình :: Bỏ mất thông tin quan trọng nhất là vị trí.
- [ ] Hỏi đúng một nhà sát vách :: Nhà đó có thể là ngoại lệ.
:::

:::hoi nhac-1 tay
Nhắc bài Vector. Một cột tính bằng đồng, một cột tính bằng tuổi. Khoảng cách Euclid sẽ thế nào?
- [x] Chỉ còn là chênh lệch tiền :: KNN sống bằng khoảng cách nên **phải** chuẩn hóa trước.
- [ ] Cân bằng cả hai, mỗi cột góp một nửa :: Số lớn lấn át số nhỏ.
- [ ] Không tính được :: Vẫn tính được, chỉ là vô nghĩa.
:::

# 2. Học thuộc có ích
> KNN là học sinh không học trước, nhưng được mang cả tủ sách vào phòng thi.

Lúc "train" nó chỉ cất dữ liệu, mất 0 giây. Lúc dự đoán nó mới lục tủ, tìm vài trường hợp giống nhất. Các mô hình khác thì ngược lại: học lâu, đoán nhanh.

# 3. Một con số duy nhất: k
> k là cái núm giữa overfitting và underfitting.

1. Tính khoảng cách từ điểm mới tới mọi điểm cũ.
2. Lấy $k$ điểm gần nhất.
3. Phân lớp: bỏ phiếu. Hồi quy: lấy trung bình.

- $k = 1$: ranh giới ngoằn ngoèo, một điểm nhiễu cũng tạo ra một ốc đảo. Variance cao.
- $k = n$: luôn đoán lớp đông nhất. Bias cao.
- Chọn $k$ bằng cross-validation. Hai lớp thì chọn số lẻ cho khỏi hòa.

**Lời nguyền nhiều chiều**: trong 1 000 chiều, điểm gần nhất và điểm xa nhất cách bạn gần như bằng nhau. "Hàng xóm" mất nghĩa. KNN vẫn chạy tốt trên embedding vì embedding được **học** để gần nhau là giống nhau, và dữ liệu thật chỉ nằm trên một phần nhỏ của không gian.

**Chi phí**: mỗi lần đoán phải đọc hết $n$ điểm, $O(nd)$. Có hàng triệu điểm thì dùng cấu trúc tìm gần đúng như HNSW. Đó chính là vector database ở Phase 8.

:::hoi vi-sao tay
Vì sao RAG được gọi là "KNN cho văn bản"?
- [ ] Vì cả hai đều dùng mạng neural để đổi câu hỏi thành câu trả lời mà không cần tìm kiếm :: KNN không dùng.
- [x] Vì nó tìm k đoạn văn có embedding gần câu hỏi nhất rồi dùng chúng để trả lời :: Chỉ khác ở bước cuối: thay vì bỏ phiếu thì đưa cho LLM đọc.
- [ ] Vì cả hai đều có tên ba chữ cái :: Không phải vậy.
:::

# 4. Hỏi hàng xóm
> Điểm trắng ở giữa là điểm mới.

## Tính tay một lần

Điểm mới ở (2, 2). Bốn điểm cũ:

| Điểm | Lớp | Khoảng cách tới (2, 2) | Hạng |
|---|---|---|---|
| (1, 2) | đỏ | 1 | 1 |
| (3, 3) | xanh | $\sqrt{2} \approx 1{,}41$ | 2 |
| (2, 4) | xanh | 2 | 3 |
| (6, 2) | đỏ | 4 | 4 |

Với $k = 1$: đỏ. Với $k = 3$: hai xanh, một đỏ, nên **xanh**. Đổi $k$ là đổi kết quả.

**Bẫy đơn vị.** Một cột là tuổi (20 tới 60), một cột là lương (5 000 000 tới 50 000 000). Khoảng cách gần như chỉ do cột lương quyết định, cột tuổi coi như không tồn tại. Vì vậy với KNN, **chuẩn hóa là bắt buộc**. Quên nó thì code vẫn chạy, chỉ là kết quả tệ mà không rõ vì sao.


:::thuat khoa=knn
## Tìm k hàng xóm
goi: du_doan(diem, moi, k)
nhap: diem = [[1, 1, "ồn"], [2, 1.5, "ồn"], [1.5, 3, "ồn"], [4, 4, "yên"], [5, 3, "yên"], [4.5, 5, "yên"], [2.8, 2.6, "yên"]] :: Các nhà đã biết (x, y, loại)
nhap: moi = [2.5, 2.2] :: Nhà mới
nhap: k = 3 :: Số hàng xóm
mau: Chỉ hỏi một nhà | k=1
mau: Hỏi tất cả | k=7
kiem: 1 <= k <= len(diem) <= 10 and len(moi) == 2 and all(len(d) == 3 for d in diem) :: Tối đa 10 nhà, k từ 1 tới số nhà.
ve: diem [list(d) for d in diem] | tam=[moi] | doan=[[*moi, diem[j][0], diem[j][1]] for j in gan] | sang=[i] if i is not None else gan | ten=Dấu cộng là nhà mới, đoạn thẳng nối tới các hàng xóm được chọn
ve: tu kc | sang=gan if i is None else i | ten=Khoảng cách tới từng nhà
ve: tu phieu | ten=Phiếu
bien: ket_qua
---
import math
#%%
def du_doan(diem, moi, k):
    kc, gan, phieu, i, ket_qua = {}, [], {}, None, None
    for i, (x, y, loai) in enumerate(diem):  #= Tính khoảng cách tới từng điểm
        kc[i] = round(math.hypot(x - moi[0], y - moi[1]), 2)  #: Nhà {i} ({loai}) cách {kc[i]}.  #+ phép tính khoảng cách
    i = None
    gan = sorted(kc, key=kc.get)[:k]  #= Lấy k điểm gần nhất  #: {k} nhà gần nhất: {gan}.
    for j in gan:  #= Mỗi hàng xóm bỏ một phiếu
        phieu[diem[j][2]] = phieu.get(diem[j][2], 0) + 1  #: Nhà {j} bỏ phiếu "{diem[j][2]}".
    ket_qua = max(phieu, key=phieu.get)  #= Loại nhiều phiếu nhất thắng  #: Kết quả: {ket_qua}.
    return ket_qua
:::

Đổi k từ 1 lên 3: kết quả lật ngược, vì nhà gần nhất là một ngoại lệ nằm lạc trong khu ồn.

# 5. Tự code: KNN
> Phân lớp, có xử lý hòa phiếu.

:::code knn
:::

# 6. Trong AI: phân loại ý định bằng vài câu mẫu
> Không train gì, chỉ cần vector.

:::chay phan_loai_y_dinh.py
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
mau = [  #: Chín câu mẫu, ba ý định. Đây là toàn bộ dữ liệu "train".
    ("tôi muốn trả hàng", "đổi trả"),
    ("làm sao để hoàn tiền", "đổi trả"),
    ("áo bị rách muốn đổi cái khác", "đổi trả"),
    ("bao giờ hàng tới", "giao hàng"),
    ("đơn của tôi đang ở đâu", "giao hàng"),
    ("ship mất mấy ngày", "giao hàng"),
    ("quên mật khẩu", "tài khoản"),
    ("không đăng nhập được", "tài khoản"),
    ("đổi số điện thoại đăng nhập", "tài khoản"),
]
cau_mau = [c for c, _ in mau]  #: Tách riêng phần câu để đem đi đổi thành vector.
v = TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 4)).fit(cau_mau)  #: Biến câu thành vector, dựa trên các mẩu 2 tới 4 ký tự. Mẩu hiếm được tính nặng hơn mẩu ở đâu cũng có.
V = v.transform(cau_mau).toarray()  #: Mỗi câu mẫu một hàng, đã chuẩn hóa về độ dài 1.
def y_dinh(cau, k=3, nguong=0.3):
    d = V @ v.transform([cau]).toarray()[0]  #: Độ giống của câu mới với cả 9 câu mẫu, bằng dot product.
    tot = np.argsort(-d)[:k]  #: Ba câu giống nhất.
    phieu = {}
    for i in tot:
        nhan = mau[i][1]
        phieu[nhan] = phieu.get(nhan, 0) + d[i]  #: Phiếu nặng nhẹ theo độ giống, câu càng giống càng có tiếng nói.
    ten = max(phieu, key=phieu.get)
    return ten if d[tot[0]] >= nguong else "không rõ, chuyển cho người"  #: Câu giống nhất mà còn dưới 0.3 thì đừng cố đoán. Câu cuối bên dưới chỉ được 0.24, nhờ vài mẩu chữ trùng tình cờ.
for c in ("hoàn lại tiền cho tôi", "đơn hàng đang ở đâu rồi", "mật khẩu sai hoài", "hôm nay trời đẹp"):
    print(f"{c:28} → {y_dinh(c)}")
:::

Thêm một ý định mới chỉ là thêm vài câu mẫu, không phải train lại. Ngưỡng giống tối thiểu giúp nó biết nói "không rõ".

# 7. Lỗi hay gặp
> KNN không cãi lại dữ liệu xấu.

:::hoi loi-1 tay
Chọn k bằng cách đo độ chính xác **trên chính dữ liệu train**. Kết quả luôn là k = 1, đúng 100%. Vì sao?
- [ ] k = 1 thật sự là lựa chọn tốt nhất cho dữ liệu này :: Nó chỉ tốt vì được hỏi bài đã biết đáp án.
- [x] Hàng xóm gần nhất của một điểm là chính nó :: Phải bỏ chính điểm đó ra, hoặc dùng cross-validation.
- [ ] Vì dữ liệu ít :: Nhiều dữ liệu thì vẫn vậy.
:::

:::hoi loi-2
Khoảng cách trong nhiều chiều. In ra gì?
```
import numpy as np
r = np.random.default_rng(0)
for d in (2, 1000):
    X = r.random((500, d)); q = r.random(d)
    k = np.linalg.norm(X - q, axis=1)
    print("xa gấp" , "nhiều lần" if k.max() / k.min() > 3 else "chưa tới 3 lần")
```
- [x] xa gấp nhiều lần, rồi xa gấp chưa tới 3 lần :: Ở 2 chiều, xa nhất gấp hàng chục lần gần nhất. Ở 1 000 chiều chúng gần như bằng nhau, "gần nhất" không còn ý nghĩa.
- [ ] cả hai dòng đều là xa gấp nhiều lần :: Nhiều chiều thì khoảng cách dồn về quanh một giá trị.
- [ ] cả hai dòng đều là xa gấp chưa tới 3 lần :: Ở 2 chiều có điểm rất gần.
:::

# 8. Bài tập
> Bài cuối là bản thu nhỏ của một vector database.

:::baitap knn-hoi-quy chon-k chia-o
:::

# 9. Kiểm tra
> Nhớ chuyện hỏi hàng xóm.

:::giaithich giai-thich
KNN hoạt động thế nào? Ưu và nhược điểm so với logistic regression?
- Cất toàn bộ dữ liệu, khi có điểm mới thì tìm k điểm gần nhất và cho bỏ phiếu.
- Ưu: không cần train, ranh giới cong tùy ý, thêm dữ liệu mới rất dễ.
- Nhược: đoán chậm và tốn bộ nhớ, phải chuẩn hóa, kém khi quá nhiều chiều.
- k nhỏ thì overfitting, k lớn thì underfitting.
:::

:::hoi kt-1 tay
Tăng k từ 1 lên 50 thì ranh giới giữa hai lớp thay đổi thế nào?
- [x] Trơn hơn :: Lấy ý kiến nhiều người hơn nên bớt chạy theo từng điểm.
- [ ] Ngoằn ngoèo hơn :: Ngược lại.
- [ ] Không đổi :: k quyết định trực tiếp hình dạng ranh giới.
:::
