---
title: Cơ sở dữ liệu vector
phase: 8
order: 8
summary: So với một triệu vector ở mỗi câu hỏi thì chậm. Chấp nhận sai một chút để nhanh gấp trăm lần.
pattern: chia vùng, chỉ tìm trong vài vùng gần nhất
needs: [tim-kiem-ngu-nghia, k-means]
mainTask: ivf
lab:
  id: vector-db
  title: Tìm trong vài vùng thay vì cả thành phố
  text: Tăng số vùng được xét để đổi tốc độ lấy độ chính xác.
videos:
  - "klTvEwg3oJ4 | Vector databases are so hot right now. WTF are they? | Fireship | Cả video | Ba phút để biết nó là gì và ai làm. | Có 5000 đoạn văn thì có cần cơ sở dữ liệu vector không?"
sources:
  - "Billion-scale similarity search with GPUs | https://arxiv.org/abs/1702.08734 | Bài báo Faiss, IVF và nén vector"
  - "Hierarchical Navigable Small World graphs | https://arxiv.org/abs/1603.09320 | HNSW, chỉ mục phổ biến nhất"
  - "pgvector | https://github.com/pgvector/pgvector | Vector trong PostgreSQL, có cả IVF và HNSW"
---

# 1. Mười triệu phép nhân cho một câu hỏi
> 10 triệu đoạn văn, mỗi vector 1 024 số.

:::hoi doan-1 tay
So câu hỏi với tất cả cần bao nhiêu phép nhân?
- [ ] 10 triệu :: Mỗi vector có 1 024 số.
- [x] Khoảng 10 tỉ :: Cỡ một giây trên CPU nhiều nhân, cho **mỗi** câu hỏi. Có 100 người hỏi cùng lúc thì không chịu nổi.
- [ ] 1 024 :: Đó là một vector.
:::

:::hoi nhac-1 tay
Nhắc bài K-Means. Nó chia dữ liệu thành gì?
- [x] K nhóm, mỗi điểm thuộc về tâm gần nhất :: Chính là cách chia thành phố thành quận hôm nay.
- [ ] Hai nửa bằng nhau, mỗi nửa lại chia đôi tiếp :: Kích thước các nhóm khác nhau.
- [ ] Các hàng theo thứ tự :: Không có thứ tự.
:::

# 2. Tìm quán phở gần nhất
> Bạn không đi hỏi từng nhà trong cả thành phố.

Bạn xem mình đang ở quận nào, chỉ tìm trong quận đó. Nhanh hơn hẳn. Nhưng nếu nhà bạn ở **sát ranh giới**, quán gần nhất có khi nằm bên kia đường, thuộc quận khác. Vậy thì xem thêm hai ba quận bên cạnh.

Đó là đánh đổi của mọi cơ sở dữ liệu vector: xem càng ít càng nhanh, và càng dễ bỏ sót.

# 3. Hai loại chỉ mục
> Biết hai cái này là đủ đọc tài liệu của mọi sản phẩm.

## Khi nào so hết không còn đủ nhanh

Một câu hỏi, 1 triệu đoạn, mỗi vector 768 số: 768 triệu phép nhân, khoảng vài chục mili giây trên một lõi CPU. Nghe vẫn ổn. Nhưng 200 người hỏi mỗi giây thì cần cả chục máy.

**Tìm gần đúng** (*ANN, approximate nearest neighbor*) chấp nhận thỉnh thoảng bỏ sót để đổi lấy tốc độ gấp hàng chục lần.

## Tính tay một lần

1000 vector chia đều vào 10 vùng, mỗi vùng 100. Câu hỏi xét 2 vùng gần nhất: so với 10 tâm, rồi 200 vector. Tổng **210** thay vì 1000.

Đáp án thật nằm trong vùng thứ ba thì sao? Bỏ sót. Xét 3 vùng thì tìm ra, đổi lại phải so 310.

**Recall@10** đo việc này: 10 kết quả đúng thật (tìm bằng cách so hết), chỉ mục tìm ra 9 thì recall là 90%.


**IVF** (chia quận). K-Means chia $n$ vector thành $k$ vùng. Lúc hỏi, chỉ so với tâm các vùng, chọn $p$ vùng gần nhất, rồi so kỹ trong đó. Số phép so:

$$
k + p \cdot \frac{n}{k}
$$

$n$ = 1 triệu, $k$ = 1 000, $p$ = 10: khoảng 11 nghìn thay vì 1 triệu.

**HNSW** (đồ thị). Mỗi vector nối với vài chục hàng xóm. Bắt đầu từ một chỗ bất kỳ, luôn bước sang hàng xóm **gần đích hơn**, tới khi không gần thêm được. Có thêm vài tầng "đường cao tốc" để đi xa cho nhanh. Nhanh và chính xác hơn IVF, đổi lại tốn RAM và xây lâu.

**Đo bằng recall@k so với tìm chính xác**: trong 10 kết quả đúng thật, chỉ mục tìm ra mấy cái? 95% trở lên thường là đủ.

**Khi nào cần?**

| Số vector | Dùng gì |
| --- | --- |
| Dưới 100 nghìn | NumPy, so hết. Bài trước là đủ |
| Đã có PostgreSQL | pgvector. Một chỗ lưu cả dữ liệu lẫn vector |
| Hàng chục triệu, nhiều người hỏi | Qdrant, Milvus, hoặc dịch vụ trả phí |

:::hoi vi-sao tay
Vì sao pgvector thường là lựa chọn đầu tiên hợp lý?
- [ ] Nó nhanh nhất trong mọi cơ sở dữ liệu vector, dù có vài nghìn hay vài tỉ vector cũng vậy :: Các hệ chuyên dụng thường nhanh hơn ở cỡ rất lớn.
- [x] Dữ liệu và vector nằm chung một giao dịch, lọc bằng SQL, không phải đồng bộ hai hệ thống :: Xóa một bài viết thì vector của nó cũng biến mất. Hai hệ tách rời thì sớm muộn cũng lệch nhau.
- [ ] Nó không cần chỉ mục :: Vẫn cần khi dữ liệu lớn.
:::

# 4. Xem mấy quận
> Dấu cam là câu hỏi. Tăng p để xét thêm vùng.

:::thuat khoa=ivf
## IVF
goi: tim(q, p)
nhap: q = [2.4, 2.5] :: Vị trí câu hỏi
nhap: p = 1 :: Số vùng được xét
mau: Xét hai vùng | p=2
mau: Xét hết, chậm mà chắc | p=3
mau: Đứng giữa một vùng | q=[1, 1]
kiem: len(q) == 2 and all(0 <= v <= 6 for v in q) and 1 <= p <= 3 :: Tọa độ từ 0 tới 6, xét 1 tới 3 vùng.
ve: diem [[*x, VUNG[i]] for i, x in enumerate(X)] + [[*q, 3]] | tam=TAM | sang=[len(X)] + ([tot[1]] if tot else []) | khung=[0, 6.5, 0, 6.5] | ten=Màu là vùng, dấu lớn là tâm vùng, viền cam là câu hỏi và kết quả
ve: tu {f"vùng {k}": f"cách {d}" + (" ← xét" if k in xet else "") for k, d in cach} | sang=[f"vùng {v}"] if v is not None else [] | ten=Khoảng cách tới tâm từng vùng
bien: da_so
---
from math import dist
X = [[0.6, 0.8], [1.4, 0.5], [1.9, 1.7], [1.0, 1.9], [4.6, 0.7], [5.4, 1.5], [4.2, 1.8], [5.7, 0.6], [3.0, 3.1], [3.4, 4.6], [2.6, 5.2], [4.1, 5.0]]
VUNG = [0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2]
TAM = [[1.2, 1.2], [5.0, 1.2], [3.3, 4.5]]
#%%
def tim(q, p):
    cach, xet, tot, v, da_so = [], [], None, None, 0
    cach = sorted(((k, round(dist(q, t), 2)) for k, t in enumerate(TAM)), key=lambda x: x[1])
    da_so = 3
    xet = [k for k, _ in cach[:p]]  #= So với tâm các vùng, chọn p vùng gần nhất  #: Tâm gần nhất là vùng {cach[0][0]}. Chỉ xét {p} trên 3 vùng.
    for v in xet:  #= Vào từng vùng được chọn
        for i, x in enumerate(X):
            if VUNG[i] == v:
                da_so += 1
                d = round(dist(q, x), 2)
                if tot is None or d < tot[0]:
                    tot = (d, i)
        tot = tuple(tot)  #= So kỹ với mọi điểm trong vùng  #: Hết vùng {v}: gần nhất tới giờ là điểm {tot[1]}, cách {tot[0]}. Đã so {da_so} lần.
    v = None
    that = min((round(dist(q, x), 2), i) for i, x in enumerate(X))
    return tot  #: {"Đúng điểm gần nhất thật." if that == tot else f"BỎ SÓT: điểm {that[1]} chỉ cách {that[0]}, nhưng nằm ở vùng {VUNG[that[1]]} không được xét."}
:::

# 5. Tự code: IVF
> Dùng lại K-Means bạn đã viết ở Phase 5.

:::code ivf
:::

# 6. Trong AI: đo đánh đổi thật
> 20 nghìn vector, tăng dần số vùng được xét.

:::chay danh_doi.py
import time
import numpy as np
r = np.random.default_rng(0)
n, d, k = 20000, 32, 128  #: 20 nghìn vector 32 chiều, chia vào 128 vùng.
def don(x):
    return x / np.linalg.norm(x, axis=1, keepdims=True)
tam_that = r.normal(size=(60, d))
X = don(tam_that[r.integers(0, 60, n)] + r.normal(0, 0.6, (n, d)))  #: Dữ liệu tụ thành 60 đám, giống văn bản thật có các chủ đề.
C = X[r.choice(n, k, replace=False)]
for _ in range(8):  #: K-Means vài vòng để đặt tâm vùng.
    g = (X @ C.T).argmax(1)
    C = don(np.array([X[g == j].mean(0) if (g == j).any() else C[j] for j in range(k)]))
g = (X @ C.T).argmax(1)
vung = [np.nonzero(g == j)[0] for j in range(k)]  #: Mỗi vùng giữ danh sách số thứ tự các vector của nó.
Q = X[r.choice(n, 200)] + r.normal(0, 0.1, (200, d))  #: 200 câu hỏi.
that = np.argsort(-(Q @ X.T), 1)[:, :10]  #: Đáp án chuẩn, tìm bằng cách so hết.
t = time.perf_counter()
for q in Q:
    np.argpartition(-(X @ q), 10)[:10]
print(f"so hết: {(time.perf_counter() - t) * 5:.2f} ms mỗi câu")
for p in (1, 2, 4, 8, 16, 32):  #: `p` là số vùng được xét. Đây là núm vặn giữa nhanh và đủ.
    t, trung, so = time.perf_counter(), 0, 0
    for q, th in zip(Q, that):
        gan = np.argsort(-(C @ q))[:p]  #: Chọn `p` vùng có tâm gần nhất.
        ids = np.concatenate([vung[j] for j in gan])
        so += k + len(ids)
        tim = ids[np.argsort(-(X[ids] @ q))[:10]]  #: Chỉ so kỹ với các vector trong những vùng đó.
        trung += len(set(tim) & set(th))
    ms = (time.perf_counter() - t) * 5
    print(f"xét {p:2} vùng: recall {trung / 2000:.0%}, so {so / 200 / n:5.1%} số vector, {ms:.2f} ms")
:::

# 7. Lỗi hay gặp
> Chỉ mục đúng mà kết quả vẫn thiếu.

:::hoi loi-1 tay
Lấy 10 vector gần nhất rồi mới lọc theo "chỉ tài liệu của phòng kế toán". Đôi lúc ra 0 kết quả. Vì sao?
- [ ] Phòng kế toán không có tài liệu :: Có hàng nghìn.
- [x] Cả 10 cái gần nhất đều của phòng khác :: Lọc phải làm **trong lúc** tìm. Kiểm tra cách cơ sở dữ liệu của bạn xử lý bộ lọc, nhiều hệ có cách riêng cho việc này.
- [ ] Chỉ mục bị hỏng :: Chỉ mục trả về đúng 10 cái gần nhất.
:::

:::hoi loi-2 tay
Xây chỉ mục IVF khi bảng mới có 100 dòng, sau đó thêm 1 triệu dòng. Recall rất kém. Vì sao?
- [ ] IVF không cho thêm dữ liệu sau khi đã xây, nên một triệu dòng mới không được lưu :: Cho thêm được.
- [x] Các tâm vùng được học từ 100 dòng đầu, không đại diện cho dữ liệu sau này :: Dữ liệu dồn hết vào vài vùng. Xây lại chỉ mục sau khi nạp xong dữ liệu. HNSW không gặp chuyện này vì không có bước học tâm.
- [ ] Vector quá dài :: Không liên quan.
:::

# 8. Bài tập
> Bài cuối tự đi trên đồ thị như HNSW.

:::baitap chon-chi-muc nen-vector di-tren-do-thi
:::

# 9. Kiểm tra
> Nhớ cách tìm quán phở theo quận.

:::giaithich giai-thich
Cơ sở dữ liệu vector tìm nhanh bằng cách nào? Nó đánh đổi điều gì?
- Không so với mọi vector mà dùng chỉ mục để chỉ xét một phần nhỏ.
- IVF chia thành vùng và chỉ tìm trong vài vùng gần câu hỏi nhất.
- HNSW đi trên đồ thị hàng xóm, mỗi bước tới gần đích hơn.
- Đổi lại có thể bỏ sót vài kết quả đúng, đo bằng recall so với tìm hết.
:::

:::hoi kt-1 tay
Ứng dụng của bạn có 30 nghìn đoạn văn. Nên dùng gì?
- [x] Mảng NumPy hoặc pgvector không cần chỉ mục :: So hết 30 nghìn vector chỉ mất vài mili giây và recall đúng 100%. Đừng giải bài toán bạn chưa gặp.
- [ ] Cụm Milvus ba máy :: Tốn công vận hành cho một việc nhỏ.
- [ ] Không dùng được tìm kiếm vector :: Hoàn toàn dùng được.
:::
