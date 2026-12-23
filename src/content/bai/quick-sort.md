---
title: Quick Sort
phase: 3
order: 12
summary: Chọn một số làm mốc, dồn số nhỏ sang trái, số lớn sang phải. Nhanh nhất trong thực tế, nhưng có lúc hỏng.
pattern: phân hoạch, chọn ngẫu nhiên, quickselect
needs: [merge-sort]
mainTask: phan-hoach
lab:
  id: quick-sort
  title: Quick Sort
  text: Xem mốc chia dãy, và dãy đã xếp làm nó chậm thành O(n²).
videos:
  - "Hoixgm4-P4M | Quick sort in 4 minutes | Michael Sambol | Dài 4 phút, xem cả video | Có hình cho bước dồn hai phía. | Sau khi phân hoạch xong, vì sao mốc không bao giờ phải dời nữa?"
books:
  - "Grokking Algorithms, bản 2 | Aditya Bhargava | Chương 4, phần Quicksort | Giải thích trường hợp trung bình và xấu nhất bằng chiều cao của call stack. | https://www.manning.com/books/grokking-algorithms-second-edition"
sources:
  - "numpy.partition | https://numpy.org/doc/stable/reference/generated/numpy.partition.html | Đưa phần tử thứ k về đúng chỗ mà không xếp cả mảng"
---

# 1. Mốc đứng ở đâu
> Dãy 5, 2, 8, 1, 9. Lấy 5 làm mốc, dồn số nhỏ hơn sang trái, số lớn hơn sang phải.

:::hoi doan-1 tay
Sau khi dồn xong, còn chưa xếp hai bên. Bạn biết chắc điều gì về số 5?
- [x] Nó đã đứng đúng chỗ cuối cùng của nó :: Bên trái toàn số nhỏ hơn, bên phải toàn số lớn hơn. Dù hai bên xếp lại thế nào, 5 vẫn ở ô đó.
- [ ] Nó đang đứng chính giữa dãy, vì hai bên luôn dài bằng nhau :: Tình cờ thôi. Nếu mốc là 1 thì nó đứng ở đầu.
- [ ] Chưa biết gì :: Đã biết có đúng hai số nhỏ hơn 5, nên 5 phải ở ô thứ 2.
:::

:::hoi nhac-1 tay
Nhắc bài Merge Sort. Bước nào làm công việc sắp xếp?
- [ ] Bước chia đôi :: Chia đôi chỉ tính chỉ số giữa, không so sánh gì.
- [x] Bước trộn, lúc quay về :: Quick sort thì ngược lại: làm việc khi chia, lúc quay về không phải làm gì.
- [ ] Cả hai như nhau :: Đếm số so sánh thì chỉ có ở bước trộn.
:::

# 2. Xếp hàng theo chiều cao, lấy bạn làm mốc
> Cả lớp đứng lộn xộn. Thầy chỉ vào bạn.

"Ai thấp hơn em này sang trái, ai cao hơn sang phải." Xong một lượt, bạn đứng đúng chỗ và không bao giờ phải dời nữa. Mỗi bên lại chọn một người làm mốc rồi làm y như vậy.

Không ai phải so với tất cả mọi người. Người bên trái không bao giờ phải so với người bên phải nữa.

# 3. Nhanh, với một điều kiện
> Tất cả nằm ở việc chọn mốc.

**Mốc chia đều:** mỗi lần còn một nửa, có log n tầng, mỗi tầng n phép so sánh. O(n log n), y như merge sort, mà không cần mảng phụ.

**Mốc lệch hẳn:** mốc luôn là số nhỏ nhất thì một bên rỗng, bên kia còn n − 1 số. Có n tầng. O(n²).

Nghe xui xẻo mới gặp? Không. Nếu luôn chọn **phần tử cuối** làm mốc thì dãy **đã xếp sẵn** chính là trường hợp xấu nhất. Mà dữ liệu đã xếp sẵn thì gặp hằng ngày.

Cách chữa: **chọn mốc ngẫu nhiên**. Khi đó không có dãy cụ thể nào luôn xấu, chỉ có xui, và xác suất xui liên tục rất nhỏ.

:::hoi vi-sao tay
Merge sort luôn O(n log n), quick sort có thể O(n²). Vì sao quick sort vẫn hay được dùng?
- [x] Nó xếp tại chỗ, và các ô nó đọc nằm sát nhau nên thực tế chạy nhanh :: Hằng số nhỏ hơn. Với mốc ngẫu nhiên, trường hợp xấu gần như không xảy ra.
- [ ] Vì nó ổn định, tức là giữ nguyên thứ tự của các phần tử bằng nhau, còn merge sort thì không :: Ngược lại, quick sort thường không ổn định.
- [ ] Vì code ngắn hơn :: Code ngắn không phải lý do các thư viện chọn nó.
:::

# 4. Mốc chia dãy làm hai
> Bấm **Đã xếp** rồi so bộ đếm với **Mặc định**.

## Phân hoạch, làm bằng tay

Dãy `[7, 2, 9, 4]`, mốc là số cuối: 4. Có hai con trỏ cùng đi từ trái: `doc` đọc từng số, `ghi` là ô để đặt số nhỏ tiếp theo.

| doc nhìn | Nhỏ hơn 4? | Làm gì | Dãy | ghi |
|---|---|---|---|---|
| 7 | Không | bỏ qua | `7 2 9 4` | 0 |
| 2 | Có | đổi chỗ với ô `ghi` | `2 7 9 4` | 1 |
| 9 | Không | bỏ qua | `2 7 9 4` | 1 |
| hết | | đổi mốc vào ô `ghi` | `2 4 9 7` | |

Số 4 đã đứng **đúng chỗ cuối cùng** của nó. Bên trái toàn số nhỏ hơn, bên phải toàn số không nhỏ hơn. Hai bên chưa xếp, nhưng từ giờ chúng độc lập với nhau.

**Bất biến:** mọi ô trước `ghi` đều nhỏ hơn mốc. Mọi ô từ `ghi` tới trước `doc` đều không nhỏ hơn mốc.

So với merge sort: merge chia thì dễ, gộp thì khó. Quick chia thì khó, gộp thì không phải làm gì.


:::thuat khoa=phan-hoach
## Quick Sort
goi: sap(ds, 0, len(ds) - 1)
nhap: ds = [5, 2, 8, 1, 9, 3, 6] :: Dãy số
mau: Đã xếp | ds=[1, 2, 3, 4, 5, 6, 7]
mau: Ngược | ds=[7, 6, 5, 4, 3, 2, 1]
mau: Toàn số bằng nhau | ds=[4, 4, 4, 4, 4]
kiem: 1 <= len(ds) <= 9 :: Nhập từ 1 tới 9 số.
ve: cot ds | tro=ghi,doc | sang=hi | vung=lo,hi | xong=[x for x in chot] | ten=Màu cam là mốc, viền đôi là số đã đúng chỗ
ve: caygoi | ten=Các lần gọi
bien: lo, hi, moc
nhan: {ds[lo:hi+1]}
chi: sap
do: ds = list(range(n)) | 2,4,8,16,32,64
---
chot = []

def chia(ds, lo, hi):
    moc, ghi = ds[hi], lo  #= Lấy số cuối làm mốc, ghi = lo  #: Mốc là {ds[hi]}. Dồn các số nhỏ hơn về đầu đoạn.
    for doc in range(lo, hi):
        if ds[doc] < moc:  #= Đọc từng số, so với mốc  #+ so sánh  #: So {ds[doc]} với mốc {moc}. || Nhỏ hơn. || Không nhỏ hơn, để yên.
            ds[ghi], ds[doc] = ds[doc], ds[ghi]  #= Nhỏ hơn thì đổi về ô ghi, ghi tiến một ô
            ghi += 1  #: Đưa {ds[ghi - 1]} về ô {ghi - 1}. Các ô trước ô {ghi} đều nhỏ hơn mốc.
    ds[ghi], ds[hi] = ds[hi], ds[ghi]  #= Hết đoạn: đưa mốc về ô ghi
    chot.append(ghi)  #: Đưa mốc {moc} về ô {ghi}. Nó đã đứng đúng chỗ.
    return ghi

def sap(ds, lo, hi):
    if lo >= hi:
        chot.extend(range(lo, hi + 1))
        return  #= Đoạn có 0 hoặc 1 số: xong
    m = chia(ds, lo, hi)  #= Chia đoạn quanh mốc
    sap(ds, lo, m - 1)  #= Xếp bên trái mốc
    sap(ds, m + 1, hi)  #= Xếp bên phải mốc  #: Đoạn {ds[lo:hi+1]} xong.
:::

Đồ thị đếm ở dưới chạy trên **dãy đã xếp**, với mốc là số cuối. Nó bám theo O(n²), và cột "so với dòng trên" cho thấy cứ gấp đôi n là gấp bốn. Cây các lần gọi khi bấm Đã xếp cũng biến thành một đường thẳng.

# 5. Tự code: phân hoạch
> Phần khó nhất của quick sort nằm gọn trong một hàm.

:::code phan-hoach
:::

# 6. Trong AI: chỉ cần top k
> Vocabulary có 100 000 token, bạn chỉ cần 50 token điểm cao nhất.

:::chay top_k.py
import random
def top_k(diem, k):
    """Quickselect: chỉ đi tiếp vào nửa có chứa ranh giới, bỏ hẳn nửa kia."""
    so_sanh = 0  #: Đếm công việc, để so với cách xếp hết.
    a = list(diem)  #: Những số còn đang xét.
    ra = []  #: Những số chắc chắn thuộc top k.
    while a and len(ra) < k:
        moc = random.choice(a)  #: Mốc ngẫu nhiên, nên không dãy nào luôn là xấu nhất.
        lon = [x for x in a if x > moc]  #: Chia ba nhóm: lớn hơn, bằng, và nhỏ hơn mốc.
        bang = [x for x in a if x == moc]
        so_sanh += len(a)
        if len(ra) + len(lon) >= k:  #: Nhóm lớn hơn đã đủ hoặc thừa: ranh giới nằm **trong** nhóm này, bỏ hết phần còn lại.
            a = lon
        else:  #: Chưa đủ: nhóm lớn và nhóm bằng chắc chắn được nhận, tìm tiếp phần thiếu ở nhóm nhỏ.
            ra += lon + bang
            a = [x for x in a if x < moc]
    return ra[:k], so_sanh
random.seed(0)
diem = [random.random() for _ in range(100_000)]
ket_qua, n = top_k(diem, 50)
print("Đúng:", sorted(ket_qua) == sorted(diem)[-50:])  #: Luôn so với cách chậm nhưng chắc chắn đúng.
print("Số phép so:", n < 600_000, "ít hơn 600 000, trong khi xếp hết cần khoảng 1,7 triệu")
:::

Phân hoạch xong mà chỉ đi tiếp vào **một** bên thì tổng chi phí là n + n/2 + n/4 + ... tức O(n). Đó là quickselect. `np.argpartition` và phần chọn top-k khi LLM sinh chữ dùng ý này. Bài Heap cho thêm một cách nữa.

# 7. Lỗi hay gặp
> Lỗi thứ hai từng làm sập nhiều hệ thống thật.

:::hoi loi-1 tay
Sau khi `chia` trả về vị trí `m`, gọi tiếp `sap(ds, lo, m)` thay vì `sap(ds, lo, m - 1)`. Chuyện gì xảy ra?
- [ ] Chậm hơn một chút vì số 5 bị xếp lại lần nữa :: Tệ hơn vậy.
- [x] Có thể đệ quy mãi, báo RecursionError :: Nếu mốc là số lớn nhất thì `m = hi`, và lần gọi sau y hệt lần gọi trước. Mốc đã đúng chỗ, phải loại nó ra.
- [ ] Kết quả sai thứ tự :: Nó thường chết trước khi kịp cho kết quả.
:::

:::hoi loi-2 tay
Trang web xếp sản phẩm bằng quick sort, mốc là phần tử cuối. Dữ liệu 50 000 sản phẩm **đã xếp sẵn** theo giá. Bấm "Xếp theo giá" thì sao?
- [ ] Nhanh nhất có thể, vì đã xếp sẵn nên không phải đổi chỗ phần tử nào :: Với insertion sort thì đúng, với cách chọn mốc này thì ngược lại.
- [x] Khoảng 1,25 tỷ phép so sánh, và đệ quy sâu 50 000 tầng :: Python báo RecursionError trước khi kịp chậm. Chọn mốc ngẫu nhiên thì hết chuyện.
- [ ] Bình thường, vẫn n log n :: Mốc luôn là số lớn nhất nên một bên luôn rỗng.
:::

# 8. Bài tập
> Bài khó là quickselect, rất hay gặp trong phỏng vấn.

:::baitap quick-sort-ngau-nhien xep-chan-le lon-thu-k
:::

# 9. Kiểm tra
> So với merge sort ở từng ý.

:::giaithich giai-thich
Vì sao chọn mốc ngẫu nhiên giúp quick sort tránh được O(n²) trong thực tế?
- O(n²) xảy ra khi mốc liên tục lệch hẳn về một phía.
- Chọn mốc theo vị trí cố định thì có những dãy hay gặp, như dãy đã xếp, luôn gây lệch.
- Chọn ngẫu nhiên thì không dãy nào luôn xấu. Muốn O(n²) phải xui ở gần như mọi lần chọn, xác suất cực nhỏ.
:::

:::hoi kt-1 tay
Chỉ cần tìm số đứng giữa (median) của một triệu số. Cách nào hợp nhất?
- [ ] Xếp cả dãy rồi lấy ô giữa :: Đúng nhưng tốn O(n log n), làm thừa việc.
- [x] Quickselect :: O(n) trung bình, vì mỗi lần phân hoạch bỏ được một bên.
- [ ] Binary Search :: Dãy chưa xếp nên không dùng được.
:::
