---
title: Big O
phase: 2
order: 2
summary: Dữ liệu tăng gấp đôi thì chương trình chậm đi bao nhiêu lần. Đọc code là đoán được.
pattern: đếm phép toán, đánh đổi bộ nhớ lấy tốc độ
needs: [vong-lap, dict-set]
mainTask: co-chung
lab:
  id: big-o
  title: Đếm phép toán
  text: Ba cách tìm hai số trùng nhau, đếm số lần so sánh của từng cách.
videos:
  - "__vX2sjlpXU | Big-O notation in 5 minutes | Michael Sambol | Dài 5 phút, xem cả video | Ngắn, đi thẳng vào cách đọc code ra Big O. | Vì sao bỏ hằng số đứng trước n?"
books:
  - "Grokking Algorithms, bản 2 | Aditya Bhargava | Chương 1, phần Big O notation | Có hình so tốc độ tăng của năm loại hay gặp. | https://www.manning.com/books/grokking-algorithms-second-edition"
sources:
  - "TimeComplexity | https://wiki.python.org/moin/TimeComplexity | Độ phức tạp của từng thao tác trên list, dict, set trong CPython"
---

# 1. Gấp đôi dữ liệu
> Đừng tính chính xác. Chỉ cần đoán nó tăng theo kiểu nào.

:::hoi doan-1 tay
Hàm này chạy mất 1 giây với 10 000 phần tử. Với 20 000 phần tử thì mất khoảng bao lâu?
```
def dem_cap(ds):
    d = 0
    for a in ds:
        for b in ds:
            if a == b:
                d += 1
    return d
```
- [ ] 2 giây :: Vòng ngoài chạy gấp đôi, nhưng mỗi lượt của nó, vòng trong cũng chạy gấp đôi.
- [x] 4 giây :: Hai vòng lồng nhau chạy n × n lượt. n gấp đôi thì n × n gấp bốn.
- [ ] 20 giây :: Phải lồng thêm hơn hai vòng nữa mới tăng nhanh như vậy.
:::

:::hoi nhac-1 tay
Nhắc bài dict và set. Kiểm tra `x in a` với `a` là list một triệu phần tử và với `a` là set một triệu phần tử khác nhau thế nào?
- [ ] Như nhau :: Cú pháp giống nhau nhưng bên trong khác hẳn.
- [x] List phải dò từng ô, set nhảy thẳng tới chỗ cần xem :: Set tính ra vị trí từ chính giá trị `x`. Bài Hash table sẽ mở nó ra xem.
- [ ] List nhanh hơn vì các phần tử nằm theo thứ tự, còn set thì xáo trộn :: `in` không biết list có xếp hay không nên vẫn dò từ đầu.
:::

# 2. Hai cách tìm người trong phòng
> Phòng có n người, bạn tìm một người tên An.

**Cách 1:** hỏi từng người "bạn tên gì?". Phòng đông gấp đôi thì lâu gấp đôi.

**Cách 2:** cầm loa hỏi "An có ở đây không?". Phòng đông bao nhiêu cũng chỉ một câu.

Cách 2 có thể chậm hơn khi phòng có ba người, vì phải đi tìm cái loa. Nhưng khi phòng có mười nghìn người, chuyện cái loa không còn đáng kể.

Big O chỉ quan tâm đúng một điều: **khi n lớn lên, thời gian tăng theo kiểu nào**. Cách 1 là O(n), cách 2 là O(1).

# 3. Vì sao không bấm giờ cho nhanh
> Bấm giờ trả lời "bao lâu trên máy tôi, hôm nay". Big O trả lời "sẽ ra sao khi dữ liệu lớn hơn".

Đo bằng đồng hồ phụ thuộc máy, phụ thuộc việc khác đang chạy, và chỉ đúng với đúng dữ liệu đó. Một đoạn code chạy 0,1 giây với 1 000 dòng test có thể chạy hơn một ngày với 1 triệu dòng thật.

| n | O(log n) | O(n) | O(n log n) | O(n²) |
|---:|---:|---:|---:|---:|
| 1 000 | 10 | 1 000 | 10 000 | 1 000 000 |
| 1 000 000 | 20 | 1 000 000 | 20 000 000 | 1 000 000 000 000 |

Python làm được khoảng 10 triệu phép đơn giản mỗi giây. Nhìn cột cuối: một nghìn tỷ phép là hơn một ngày.

**Cái Big O không nói:** hằng số. Hai thuật toán cùng O(n) vẫn có thể hơn kém nhau 100 lần, như vòng lặp Python so với NumPy. Vì vậy: dùng Big O để loại cách làm sai kiểu, rồi mới bấm giờ để chọn giữa các cách còn lại.

## Định nghĩa cho đúng

Nói thuật toán là **O(n²)** nghĩa là: khi n đủ lớn, số phép tính không vượt quá một hằng số nhân với n². Đây là **mức trần**, và chỉ nói về **dữ liệu lớn**.

Thử một ví dụ: thuật toán làm đúng `3n² + 100n + 500` phép. Với n = 10, phần `100n` lớn nhất. Với n = 10 000, phần `3n²` là 300 triệu, còn `100n` chỉ 1 triệu. n càng lớn, số hạng bậc cao càng nuốt hết phần còn lại. Vì vậy chỉ giữ nó, rồi bỏ luôn hệ số 3.

**Tốt nhất, xấu nhất, trung bình.** Tìm một người trong danh sách: may thì người đầu tiên, xui thì người cuối. Khi không nói gì thêm, người ta nói về trường hợp **xấu nhất**, vì đó là lời hứa chắc chắn.

:::chay dem_buoc.py
def dem(n):
    buoc = 0
    for i in range(n):  #: Vòng ngoài chạy n lượt.
        for j in range(i + 1, n):  #: Vòng trong ngắn dần: n-1, n-2, ... tới 0. Đây là mẫu "so mọi cặp".
            buoc += 1
    return buoc
truoc = None
for n in (100, 200, 400, 800):
    b = dem(n)
    print(n, b, "" if truoc is None else f"gấp {b / truoc:.2f}")  #: n gấp đôi thì số bước gấp **bốn**. Đó là dấu vân tay của O(n²), dù mỗi cặp chỉ so một lần nên thật ra là n²/2.
    truoc = b
:::

Mẹo nhận dạng bằng cách đo: n gấp đôi mà thời gian không đổi là O(1), tăng một chút là O(log n), gấp đôi là O(n), gấp bốn là O(n²), gấp tám là O(n³).

# 4. Đếm từng phép so sánh
> Cùng một câu hỏi: trong dãy có hai số nào trùng nhau không?

:::thuat
## So từng cặp
goi: trung(ds)
nhap: ds = [4, 7, 1, 9, 3] :: Dãy số
mau: Trùng ngay đầu | ds=[4, 4, 1, 9, 3]
mau: Trùng ở cuối | ds=[4, 7, 1, 9, 9]
mau: Rỗng | ds=[]
kiem: len(ds) <= 12 :: Tối đa 12 số.
ve: day ds | tro=i,j | sang=i,j | ten=Dãy
bien: i, j
do: ds = list(range(n)) | 4,8,16,32,64
---
def trung(ds):
    for i in range(len(ds)):
        for j in range(i + 1, len(ds)):
            if ds[i] == ds[j]:  #+ so sánh  #: So {ds[i]} với {ds[j]}. || Trùng nhau. || Khác nhau.
                return True
    return False  #: Đã so mọi cặp, không có cặp nào trùng.
## Sắp rồi so hai ô cạnh nhau
goi: trung(ds)
nhap: ds = [4, 7, 1, 9, 3] :: Dãy số
mau: Có số trùng | ds=[4, 7, 1, 9, 4]
kiem: 1 <= len(ds) <= 12 :: Nhập từ 1 tới 12 số.
ve: day a | tro=i | sang=i,i+1 | ten=Dãy sau khi sắp
bien: i
do: ds = list(range(n)) | 4,8,16,32,64
---
def trung(ds):
    a = sorted(ds)  #: sorted tốn khoảng n × log n phép, ở đây ghi là {round(len(ds) * math.log2(max(len(ds), 1)))}.  #+ so sánh {round(len(ds) * math.log2(max(len(ds), 1)))}
    for i in range(len(a) - 1):
        if a[i] == a[i + 1]:  #+ so sánh  #: So {a[i]} với {a[i + 1]}. || Hai số trùng nhau đã nằm cạnh nhau. || Khác nhau, đi tiếp.
            return True
    return False  #: Hết dãy. Số trùng nếu có thì đã phải đứng cạnh nhau.
## Nhớ bằng set
goi: trung(ds)
nhap: ds = [4, 7, 1, 9, 3] :: Dãy số
mau: Có số trùng | ds=[4, 7, 1, 9, 4]
kiem: len(ds) <= 12 :: Tối đa 12 số.
ve: day ds | tro=i | sang=i | ten=Dãy
ve: hang sorted(da_gap) | ten=Set các số đã gặp
do: ds = list(range(n)) | 4,8,16,32,64
---
def trung(ds):
    da_gap = set()  #: Bắt đầu với một set rỗng.
    for i, x in enumerate(ds):
        if x in da_gap:  #+ so sánh  #: {x} đã gặp chưa? || Rồi. || Chưa.
            return True
        da_gap.add(x)  #: Nhớ lại {x}. Set giờ có {len(da_gap)} số.
    return False  #: Đi đúng một lượt, không gặp lại số nào.
:::

## Đọc code ra Big O

- **Một vòng lặp qua n phần tử:** O(n).
- **Vòng lồng vòng:** nhân với nhau, O(n²).
- **Làm xong việc này rồi tới việc kia:** cộng, và chỉ giữ cái lớn nhất. O(n log n) + O(n) là O(n log n).
- **Mỗi bước bỏ đi một nửa:** O(log n).
- **Bỏ hằng số:** 3n là O(n), vì n gấp đôi thì 3n cũng gấp đôi.

Bộ nhớ cũng tính như vậy. Cách so từng cặp chỉ cần hai biến, là O(1). Cách dùng set phải nhớ tới n số, là O(n). Nó **trả bằng bộ nhớ để mua tốc độ**, một đánh đổi bạn sẽ gặp mãi.

# 5. Tự code: hai dãy có số chung không
> Cách tự nhiên nhất là O(n × m). Hãy làm cho nó thành O(n + m).

:::code co-chung
:::

# 6. Trong AI: chi phí của attention
> Vì sao context dài gấp đôi lại tốn hơn gấp đôi.

:::chay attention.py
def so_cap(n_token):  #: Trong attention, mỗi token phải tính một điểm với mọi token, kể cả chính nó.
    """Mỗi token nhìn mọi token, nên phải tính n x n điểm."""
    return n_token * n_token

truoc = None  #: Nhớ kết quả dòng trước để so.
for n in (1_000, 2_000, 4_000, 8_000):  #: Mỗi lần gấp đôi độ dài.
    c = so_cap(n)  #: Số điểm phải tính.
    gap = "" if truoc is None else f"  gấp {c / truoc:.0f} lần dòng trên"  #: Dòng đầu chưa có gì để so nên để trống.
    print(f"{n:>6} token: {c:>12,} điểm attention{gap}")  #: `:>12,` là canh phải 12 cột, có dấu phẩy ngăn hàng nghìn.
    truoc = c  #: Dòng này thành "dòng trước" của lượt sau.
:::

Trong Transformer, mỗi token so với mọi token khác, nên attention là O(n²) theo độ dài context. Đó là lý do người ta phải nghĩ ra KV cache, FlashAttention và nhiều cách rút gọn khác. Bạn sẽ tự viết attention ở Phase 7.

# 7. Lỗi hay gặp
> Có những phép O(n) nấp trong một dòng code trông rất vô hại.

:::hoi loi-1 tay
Hàm này là O gì, với n là độ dài của `a` và `b`?
```
def chung(a, b):
    ra = []
    for x in a:
        if x in b:
            ra.append(x)
    return ra
```
- [ ] O(n) :: Chỉ thấy một vòng `for`, nhưng `x in b` với `b` là list là một vòng lặp ẩn.
- [x] O(n²) :: `x in b` dò từng ô của list. n lượt, mỗi lượt tới n phép. Đổi `b` thành set thì còn O(n).
- [ ] O(log n) :: Không có bước nào bỏ được một nửa dữ liệu.
:::

:::hoi loi-2 tay
Thêm n phần tử vào **đầu** list bằng `ds.insert(0, x)` tốn tổng cộng bao nhiêu?
- [ ] O(n) :: Đó là khi dùng `append` ở cuối.
- [x] O(n²) :: Mỗi lần chèn vào đầu phải dời mọi phần tử sang phải một ô. Muốn thêm ở đầu thì dùng `collections.deque`.
- [ ] O(1) :: Một lần chèn đã là O(n) rồi.
:::

# 8. Bài tập
> Trước khi viết, nói ra Big O của cách bạn định làm.

:::baitap phan-tu-thieu tong-doan-truoc cap-tong
:::

# 9. Kiểm tra
> Nói thành lời cho một người chưa học lập trình cũng hiểu.

:::giaithich giai-thich
Vì sao một thuật toán O(n) có thể chạy chậm hơn thuật toán O(n²) khi n nhỏ, nhưng chắc chắn thắng khi n đủ lớn?
- Big O bỏ qua hằng số, tức chi phí của mỗi phép và phần chuẩn bị ban đầu.
- Khi n nhỏ, phần bị bỏ qua đó có thể lớn hơn cả phần còn lại.
- Khi n tăng, n² tăng nhanh hơn n, nên tới một lúc nào đó nó vượt qua mọi hằng số.
:::

:::hoi kt-1 tay
Một hàm gọi `sorted(a)` rồi duyệt một lượt. Tổng cộng là O gì?
- [ ] O(n) :: Phần sắp xếp tốn hơn phần duyệt và không thể bỏ qua.
- [x] O(n log n) :: Cộng O(n log n) với O(n), giữ cái lớn hơn.
- [ ] O(n² log n) :: Hai việc làm lần lượt thì cộng, không nhân.
:::

:::hoi kt-2 tay
Cách nào dùng nhiều bộ nhớ hơn để chạy nhanh hơn?
- [x] Cất kết quả đã tính vào dict :: Đây là cache. Tốn O(n) bộ nhớ, đổi lại không phải tính lại.
- [ ] Sắp xếp list tại chỗ :: `a.sort()` gần như không cần thêm bộ nhớ theo cách bạn nhìn thấy, và không phải để đổi lấy tốc độ tra cứu bằng bộ nhớ.
- [ ] Đọc file từng dòng :: Ngược lại, cách này tiết kiệm bộ nhớ.
:::
