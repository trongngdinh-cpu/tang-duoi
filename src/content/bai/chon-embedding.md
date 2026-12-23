---
title: Chọn mô hình embedding
phase: 10
order: 3
summary: Bảng xếp hạng không biết dữ liệu của bạn. Đọc đúng các thông số, thử trên câu hỏi thật, và chuẩn bị ngày phải đổi.
pattern: thử trên dữ liệu của mình, rồi mới tin
needs: [chunking, vector-db]
mainTask: cat-chieu
lab:
  id: chon-embedding
  title: Cắt bớt số chiều
  text: Giữ 2, 4, 8 chiều đầu. Thứ hạng còn đúng tới đâu?
sources:
  - "Matryoshka Representation Learning | https://arxiv.org/abs/2205.13147 | Vector cắt ngắn được mà vẫn dùng được"
  - "MTEB | https://arxiv.org/abs/2210.07316 | Bộ so sánh mô hình embedding"
  - "BGE M3 | https://arxiv.org/abs/2402.03216 | Mô hình đa ngôn ngữ mở, có tiếng Việt"
---

# 1. Mua giày theo điểm đánh giá
> 4,9 sao từ mười nghìn người chạy marathon. Bạn cần giày đi mưa.

:::hoi doan-1 tay
Mô hình đứng đầu bảng xếp hạng tiếng Anh. Kho của bạn là nội quy tiếng Việt. Chọn luôn?
- [ ] Có, đứng đầu bảng thì ngôn ngữ nào cũng làm tốt nhất :: Tốt nhất ở việc người ta đo.
- [x] Phải thử: lấy 50 câu hỏi thật, đo recall của 3 ứng viên :: Mất một buổi. Mô hình hạng mười có tiếng Việt tử tế rất dễ thắng.
- [ ] Không bao giờ dùng bảng xếp hạng :: Dùng để lọc ra ứng viên thì tốt.
:::

:::hoi nhac-1 tay
Nhắc bài Vector DB. 10 triệu vector 1 024 chiều, float32, chiếm bao nhiêu RAM?
- [ ] 10 GB :: Mỗi số 4 byte.
- [x] Khoảng 41 GB :: 10 triệu × 1 024 × 4 byte. Cắt còn 256 chiều thì còn 10 GB. Hôm nay sẽ biết khi nào cắt được.
- [ ] 410 GB :: Dư một số 0.
:::

# 2. Búp bê Nga
> Mở con lớn ra có con nhỏ, vẫn là một con búp bê hoàn chỉnh.

Vector thường thì các chiều ngang hàng nhau, bỏ một nửa là mất một nửa thông tin ngẫu nhiên. Mô hình *Matryoshka* được dạy để **những chiều đầu quan trọng nhất**: 64 chiều đầu đã dùng được, 256 thì tốt, đủ 1 024 thì tốt nhất.

Nhờ vậy có thể tìm nhanh bằng búp bê nhỏ trước, rồi xem kỹ vài chục ứng viên bằng búp bê lớn.

# 3. Đọc bảng thông số
> Sáu dòng cần xem trước khi chọn.

## Đừng chọn theo bảng xếp hạng

Bảng xếp hạng (như MTEB) đo trên dữ liệu của **người khác**, đa số là tiếng Anh. Model đứng thứ 3 ở đó có thể đứng thứ 10 trên quy chế đào tạo của trường bạn.

Cách chọn đúng, mất khoảng một buổi:
1. Viết 50 câu hỏi thật, ghi mỗi câu đoạn nào trong kho là đáp án.
2. Chọn 3 tới 4 model có tiếng Việt.
3. Nhúng cả kho bằng từng model, đo recall@5 trên 50 câu đó.
4. Hai model gần bằng nhau thì lấy cái nhỏ hơn, rẻ hơn.

## Tính tay bộ nhớ

1 triệu đoạn, mỗi vector 1024 số, mỗi số 4 byte: $10^6 \times 1024 \times 4 \approx$ **4 GB**, phải nằm trong RAM. Cắt còn 256 chiều: 1 GB. Nén mỗi số còn 1 byte nữa: 256 MB.

Từ 4 GB xuống 256 MB, và nếu làm hai vòng (tìm thô bằng bản nhỏ, chấm lại vài chục ứng viên bằng bản đủ) thì gần như không mất gì.


| Thông số | Vì sao quan trọng |
| --- | --- |
| Ngôn ngữ | Không có tiếng Việt trong lúc train thì bỏ |
| Độ dài tối đa | Phần vượt bị cắt **âm thầm**, đoạn 800 token với mô hình 512 token là mất đuôi |
| Số chiều | RAM và tốc độ, có hỗ trợ cắt ngắn không |
| Tiền tố | Nhiều mô hình đòi `query:` và `passage:`, quên là kém hẳn |
| Giấy phép và nơi chạy | Dữ liệu có được gửi ra ngoài không |
| Giá và tốc độ | Nhúng lại toàn kho tốn bao nhiêu |

**Cắt chiều** đúng cách: lấy $m$ số đầu rồi **chuẩn hóa lại** về độ dài 1.

$$
v' = \frac{v_{1:m}}{\lVert v_{1:m} \rVert}
$$

Chỉ làm vậy với mô hình được dạy cho việc này. Mô hình thường mà cắt thì hỏng nhiều.

**Fine-tune embedding?** Có vài nghìn cặp (câu hỏi, đoạn đúng) của chính mình thì cải thiện thường rõ. Nhưng làm sau cùng, sau khi đã sửa khâu đọc, khâu cắt và thêm tìm theo chữ.

:::hoi vi-sao tay
Vì sao lưu **tên và phiên bản mô hình** cạnh mỗi vector?
- [x] Vector của hai mô hình khác nhau không so được, và một ngày nào đó bạn sẽ đổi :: Không ghi thì tới lúc đó không biết cái nào cũ cái nào mới. Trộn lẫn là hỏng mà không có lỗi nào hiện ra.
- [ ] Để cuối tháng tính tiền cho đúng, vì mỗi mô hình có một giá riêng cho từng token :: Có thể, nhưng không phải lý do chính.
- [ ] Luật bắt buộc :: Không có luật nào.
:::

# 4. Búp bê nhỏ xếp hạng có đúng không
> Mỗi hàng là một tài liệu. Chiều đầu quan trọng hơn.

:::thuat khoa=cat-chieu
## Cắt chiều rồi so
goi: so(m, thu)
nhap: m = 2 :: Giữ mấy chiều đầu
nhap: thu = 3 :: Lấy mấy ứng viên để xem kỹ
mau: Giữ 4 chiều | m=4
mau: Lấy ít ứng viên quá | m=1 | thu=1
mau: Đủ 8 chiều | m=8
kiem: 1 <= m <= 8 and 1 <= thu <= 5 :: Giữ 1 tới 8 chiều, 1 tới 5 ứng viên.
ve: nhiet [[round(x, 2) if j < m or pha == 2 else 0 for j, x in enumerate(v)] for v in [Q] + D] | hang=["hỏi"] + [f"đoạn {i + 1}" for i in range(5)] | ten=Các chiều đang được dùng
ve: tu tho | sang=[f"đoạn {i + 1}" for i in uv] | ten=Điểm thô, sáng là ứng viên
ve: tu ky | sang=[max(ky, key=ky.get)] if ky else [] | ten=Điểm đủ 8 chiều
---
from math import sqrt
Q = [0.7, 0.5, 0.3, 0.25, 0.2, 0.15, 0.1, 0.1]
D = [[0.72, 0.45, 0.1, 0.4, -0.2, 0.2, -0.1, 0.1], [0.66, 0.52, 0.32, 0.24, 0.22, 0.12, 0.12, 0.1], [0.5, -0.6, 0.4, 0.2, 0.1, 0.3, 0.2, 0.1], [0.6, 0.6, -0.3, -0.2, 0.1, 0.2, 0.2, -0.1], [-0.4, 0.5, 0.5, 0.4, 0.3, 0.1, 0.1, 0.2]]
def cos(a, b): return sum(x * y for x, y in zip(a, b)) / sqrt(sum(x * x for x in a) * sum(y * y for y in b))
#%%
def so(m, thu):
    tho, ky, uv, pha = {}, {}, [], 1
    tho = {f"đoạn {i + 1}": round(cos(Q[:m], d[:m]), 3) for i, d in enumerate(D)}  #= Chấm mọi đoạn bằng m chiều đầu, có chuẩn hóa lại  #: Dùng {m}/8 chiều, rẻ hơn {8 / m:.1f} lần.
    uv = sorted(range(5), key=lambda i: -tho[f"đoạn {i + 1}"])[:thu]  #= Giữ vài ứng viên  #: Ứng viên: {', '.join(f'đoạn {i + 1}' for i in uv)}.
    pha = 2
    ky = {f"đoạn {i + 1}": round(cos(Q, D[i]), 3) for i in uv}  #= Chấm lại ứng viên bằng đủ 8 chiều
    that = max(range(5), key=lambda i: cos(Q, D[i])) + 1
    tot = max(ky, key=ky.get)
    return tot  #: Chọn {tot}. {'Đúng là đoạn tốt nhất.' if tot == f'đoạn {that}' else f'SAI: tốt nhất là đoạn {that}, nhưng nó đã bị loại từ vòng đầu.'}
:::

# 5. Tự code: hai vòng bằng búp bê Nga
> Vòng đầu nhỏ và nhanh, vòng sau đủ chiều.

:::code cat-chieu
:::

# 6. Trong AI: cắt chiều mất bao nhiêu
> So vector có dạy kiểu Matryoshka (chiều đầu mang nhiều thông tin) với vector thường.

:::chay cat_chieu.py
import numpy as np
r = np.random.default_rng(0)
n, d = 4000, 256
def kho(kieu):  #: Tạo kho vector và 100 câu hỏi, mỗi câu là một vector trong kho cộng nhiễu.
    if kieu == "thường":
        w = np.ones(d)  #: Mọi chiều quan trọng như nhau.
    else:
        w = (np.arange(d) + 8.0) ** -0.6  #: Kiểu Matryoshka: chiều đầu mang nhiều thông tin, giảm dần về sau.
    X = r.normal(size=(n, d)) * w
    q = X[r.choice(n, 100, replace=False)] + r.normal(size=(100, d)) * w * 1.1
    return X, q
def cd(x):  #: Đưa về độ dài 1.
    return x / np.linalg.norm(x, axis=-1, keepdims=True)
def recall(X, q, m, thu=10):
    that = np.argpartition(-(cd(q) @ cd(X).T), 10)[:, :10]  #: 10 kết quả tốt nhất khi dùng **đủ** chiều.
    nho = cd(q[:, :m]) @ cd(X[:, :m]).T  #: Chỉ dùng `m` chiều đầu, và phải chuẩn hóa **lại**.
    tho = np.argpartition(-nho, thu)[:, :thu]  #: Lấy `thu` ứng viên. Lấy 100 thì vòng hai chấm lại đủ chiều sẽ nhặt đúng ra.
    return np.mean([len(set(a) & set(b)) / 10 for a, b in zip(that, tho)])
K = {k: kho(k) for k in ("thường", "Matryoshka")}
print("số chiều giữ      thường   Matryoshka   Matryoshka, lấy 100 rồi chấm lại đủ chiều")
for m in (16, 32, 64, 128):
    a = recall(*K["thường"], m)
    b = recall(*K["Matryoshka"], m)
    c = recall(*K["Matryoshka"], m, 100)
    print(f"{m:8} ({d // m:2} lần) {a:10.0%} {b:12.0%} {c:18.0%}")
:::

Con số là tỉ lệ trùng với 10 kết quả tốt nhất khi dùng đủ chiều. Hai vòng lấy lại gần hết phần mất.

# 7. Lỗi hay gặp
> Sai mà điểm số trông vẫn bình thường.

:::hoi loi-1 tay
Đổi mô hình embedding, nhúng lại dần dần trong nền. Trong hai ngày đó kết quả tìm rất kỳ lạ. Vì sao?
- [ ] Mô hình mới kém hơn mô hình cũ, nên càng nhúng lại nhiều thì kết quả tìm càng tệ đi :: Hai ngày sau lại tốt.
- [x] Kho lẫn vector của hai mô hình, câu hỏi chỉ được nhúng bằng một :: Phải dựng kho mới **song song**, xong hết rồi chuyển một lần. Bài Chỉ mục sống sẽ làm.
- [ ] Máy chủ quá tải :: Sẽ chậm, không phải sai.
:::

:::hoi loi-2
Cắt chiều mà quên chuẩn hóa lại. In ra gì?
```
import numpy as np
a, b = np.array([0.6, 0, 0.8]), np.array([0.28, 0, 0.96])
q = np.array([1.0, 0, 0])
print(round(float(a[:2] @ q[:2]), 2), round(float(b[:2] @ q[:2]), 2))
```
- [ ] 1.0 1.0 :: Đúng là phải ra vậy nếu có chuẩn hóa: cả hai cùng hướng với q khi còn 2 chiều.
- [x] 0.6 0.28 :: Độ dài phần còn lại khác nhau nên dot product không còn là cosine. Thứ hạng lệch mà không có lỗi nào báo.
- [ ] 0.0 0.0 :: Chiều đầu khác 0.
:::

# 8. Bài tập
> Bài cuối là so hai mô hình một cách có trách nhiệm.

:::baitap tien-to nhung-tiet-kiem so-mo-hinh
:::

# 9. Kiểm tra
> Nhớ đôi giày đi mưa.

:::giaithich giai-thich
Bạn chọn mô hình embedding cho kho tài liệu tiếng Việt thế nào?
- Lọc ứng viên theo ngôn ngữ, độ dài tối đa, số chiều, giấy phép và nơi được phép xử lý dữ liệu.
- Dựng vài chục câu hỏi thật có đáp án, đo recall của từng ứng viên trên chính kho của mình.
- Dùng đúng tiền tố, chuẩn hóa vector, và kiểm tra đoạn có bị cắt đuôi không.
- Lưu tên mô hình cạnh vector vì sau này sẽ phải đổi và nhúng lại toàn bộ.
:::

:::hoi kt-1 tay
Hai mô hình: A recall 86%, B recall 84%, đo trên 40 câu hỏi. Chọn A?
- [ ] Chắc chắn rồi, hơn 2% trên cùng một bộ câu hỏi :: 2% của 40 câu chưa tới một câu.
- [x] Coi như ngang nhau, chọn theo giá, tốc độ, số chiều :: Hoặc thu thêm câu hỏi nếu thật sự cần biết.
- [ ] Chọn B vì ít hơn :: Không có lý do gì.
:::
