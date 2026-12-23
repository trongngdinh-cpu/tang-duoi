---
title: List và tuple
phase: 1
order: 6
summary: List giống vector của C++ tới mức nào, thao tác nào nhanh, thao tác nào chậm.
pattern: mảng động
needs: [vong-lap]
mainTask: lon-nhat
videos:
  - id: W8KRzm-HUcc
    title: "Python Tutorial for Beginners 4: Lists, Tuples, and Sets"
    range: Dài 29:05, xem cả video
    why: Đi qua gần hết method của list.
    ask: sort() và sorted() khác nhau thế nào?
  - id: ajrtAuDg3yw
    title: "Python Tutorial: Slicing Lists and Strings"
    range: Dài 10:44, xem cả video
    why: Slice dùng rất nhiều khi làm việc với dữ liệu.
    ask: a[::2] lấy ra những phần tử nào?
pcc: Chương 3 và chương 4 | Hai chương ngắn, nhiều bài tập về list.
sources:
  - title: Data Structures, mục Lists và Tuples
    url: https://docs.python.org/3/tutorial/datastructures.html
    note: Method của list, vì sao thêm bớt ở đầu list chậm, và deque
    checked: "2026-12-22"
---

# 1. Sửa list ở trong hàm
> Nhớ lại chuyện nhãn dán.

:::hoi doan-1
In ra gì?
```
def them(ds):
    ds.append(4)

a = [1, 2, 3]
them(a)
print(a)
```
- [ ] [1, 2, 3] :: Sẽ đúng nếu gọi hàm mà chép list, như truyền `vector` theo giá trị trong C++. Python không chép.
- [x] [1, 2, 3, 4] :: `ds` là thêm một nhãn dán lên cùng list với `a`. Sửa qua `ds` thì `a` cũng thấy, giống truyền `vector&` trong C++.
- [ ] None :: Hàm không trả về gì, nhưng `print(a)` in list chứ không in kết quả của hàm.
:::

:::hoi nhac-1
Nhắc bài vòng lặp. In ra gì?
```
for i in range(1, 4):
    if i == 3:
        break
    print(i)
```
- [x] 1 2 :: `range(1, 4)` là 1 2 3. Tới 3 thì `break` trước khi in.
- [ ] 1 2 3 :: `break` nằm trước `print` nên số 3 không được in.
- [ ] 1 2 4 :: `break` thoát hẳn vòng lặp. Và `range(1, 4)` không có số 4.
:::

# 2. Dãy ghế trong rạp
> List là một hàng ghế liền nhau, có đánh số từ 0.

Hỏi "ai ngồi ghế 5" thì trả lời được ngay, vì biết ghế 0 ở đâu là tính ra ghế 5. Thêm người vào **cuối** hàng cũng nhanh. Nhưng chèn một người vào **đầu** hàng thì mọi người phải dịch sang một ghế.

`list` của Python rất giống `vector` của C++: một mảng tự nới rộng khi đầy. Khác một điểm: mỗi ô chứa **nhãn chỉ tới object**, nên một list chứa được đủ loại kiểu.

`tuple` là list **không sửa được**. Viết bằng ngoặc tròn: `(1, 2)`.

# 3. Vì sao có thứ không sửa được
> Khóa lại đôi khi có ích.

Nếu một giá trị không bao giờ đổi, bạn đưa nó cho bất kỳ hàm nào mà không lo bị sửa lén. Bạn cũng dùng được nó làm key của dict, thứ mà list không làm được.

Quy ước hay dùng: list cho **nhiều thứ cùng loại** (danh sách điểm), tuple cho **một thứ có nhiều phần** (tọa độ, ngày tháng, kết quả trả về từ hàm).

| Thao tác trên list dài n | Tốn |
|---|---|
| `a[i]`, `a[i] = x`, `len(a)` | Không phụ thuộc n |
| `a.append(x)`, `a.pop()` | Không phụ thuộc n |
| `a.insert(0, x)`, `a.pop(0)` | Phải dịch cả n phần tử |
| `x in a` | Có thể phải nhìn cả n phần tử |

## Vì sao thêm vào cuối nhanh, chèn vào đầu chậm

Bên trong, list giữ một **dải ô nhớ liền nhau**. Mỗi ô là một mũi tên 8 byte chỉ tới object. Vì các ô liền nhau và bằng nhau nên muốn tới ô số `i`, máy chỉ cần tính `địa chỉ đầu + i × 8`. Một phép nhân, một phép cộng, dù list có 10 hay 10 triệu phần tử.

Khi dải ô đầy mà vẫn `append`, Python xin một dải **rộng hơn chỗ cần**, rồi chuyển các mũi tên sang. Nhờ phần dư đó mà những lần `append` sau không phải chuyển nữa. Tính trung bình thì mỗi lần thêm vẫn rất rẻ. Phase 3 sẽ tự viết lại cơ chế này.

Còn `insert(0, x)` thì phải đẩy **mọi** mũi tên sang phải một ô để lấy chỗ. List dài gấp mười thì chậm gấp mười.

## Các thao tác hay dùng nhất

:::chay thao_tac_list.py
a = [5, 2, 9]  #: Ngoặc vuông tạo list. Các phần tử cách nhau bằng dấu phẩy.
a.append(7)  #: Thêm vào cuối. `a.append` đọc là "hàm `append` của chính `a`". Nó sửa `a` tại chỗ và **không trả về gì**.
print(a, "dài", len(a))  #: `len` đếm số phần tử.
cuoi = a.pop()  #: Lấy phần tử cuối ra khỏi list, và đưa nó cho bạn.
print("lấy ra", cuoi, "còn", a)
a[0] = 100  #: Thay ô số 0. List vẫn là list đó, chỉ ruột đổi.
print(9 in a, a.index(9))  #: `in` hỏi có hay không. `index` hỏi ở vị trí nào, không có thì báo lỗi.
b = a + [1, 2]  #: `+` tạo list **mới**, `a` không đổi.
print(a, b)
diem = (8, 5)  #: Ngoặc tròn là tuple. Đọc được như list, nhưng `diem[0] = 9` sẽ báo lỗi.
x, y = diem  #: **Tách** tuple ra từng tên, theo đúng thứ tự. Số tên phải khớp số phần tử.
print(x, y)
:::

**Bẫy số một:** viết `a = a.append(7)`. Vì `append` trả về `None` nên bạn vừa vứt mất cả list.

# 4. Nhìn vào trong list
> Hai chương trình cuối là chỗ hay sai nhất.

:::lab
## Thêm và bớt
a = [5, 8]
a.append(9)
a.insert(0, 1)
cuoi = a.pop()
print(a, cuoi)
? 5 | [5, 8, 9] 1 | [1, 5, 8, 9] 9
## Slice là list mới
a = [10, 20, 30, 40]
b = a[1:3]
b[0] = 99
print(a, b)
? 4 | [10, 99, 30, 40] [99, 30] | [10, 20, 30, 40] [20, 30]
## List lồng nhau
hang = [0, 0]
bang = [hang, hang]
bang[0][0] = 7
print(bang)
? 4 | [[7, 0], [0, 0]] | [[7, 7], [0, 0]]
## Tách tuple
diem = (3, 5)
x, y = diem
diem = (y, x)
print(diem, x, y)
? 4 | (3, 5) 3 5 | (5, 3) 5 3
:::

Slice `a[1:3]` tạo **list mới**, nhưng chỉ chép lớp ngoài. Nếu bên trong là list khác thì hai bên vẫn chung những list con đó. Muốn chép tận cùng thì dùng `copy.deepcopy`.

`a.sort()` sắp ngay trên `a` và trả về `None`. `sorted(a)` để yên `a` và trả về list mới.

# 5. Tự code: tìm số lớn nhất
> Tự viết lại hàm max để hiểu nó làm gì.

:::code lon-nhat
:::

# 6. Trong AI: chia dữ liệu thành batch
> Không ai đưa cả triệu mẫu vào GPU một lúc.

:::chay batch.py
cau = ["mèo ngủ", "chó chạy", "chim bay", "cá bơi", "gà gáy", "bò ăn", "dê kêu"]  #: Bảy câu, giả làm dữ liệu train.
kich_thuoc = 3  #: *Batch size*: mỗi lần đưa cho model mấy mẫu.

for i in range(0, len(cau), kich_thuoc):  #: Đi từ 0, mỗi bước nhảy 3: ra 0, 3, 6. Đó là vị trí bắt đầu của từng batch.
    batch = cau[i:i + kich_thuoc]  #: Cắt từ `i` tới trước `i + 3`. Batch cuối bắt đầu ở 6, chỉ còn một câu, và slice tự dừng ở cuối list.
    print(f"batch {i // kich_thuoc}: {batch}")  #: `i // kich_thuoc` đổi vị trí 0, 3, 6 thành số thứ tự 0, 1, 2.

# Slice đi quá cuối list không báo lỗi, nên batch cuối tự ngắn lại
print(cau[6:100])  #: Đòi tới 100 mà list chỉ có 7: slice không báo lỗi. Nhưng `cau[100]`, lấy **một** phần tử, thì có báo lỗi.
:::

`range(0, n, 3)` nhảy từng 3 bước. Đây là cách chia batch đơn giản nhất, và bạn sẽ gặp lại nó trong DataLoader của PyTorch.

# 7. Lỗi hay gặp
> Lỗi đầu tiên gần như ai cũng dính khi tạo ma trận.

:::hoi loi-1
In ra gì?
```
bang = [[0] * 2] * 2
bang[0][0] = 1
print(bang)
```
- [ ] [[1, 0], [0, 0]] :: Đó là điều người viết muốn. Nhưng `* 2` ở ngoài chỉ lặp lại nhãn, cả hai hàng là một list.
- [x] [[1, 0], [1, 0]] :: Hai hàng cùng là một list. Viết đúng: `[[0] * 2 for _ in range(2)]`, mỗi lượt tạo một list mới.
- [ ] Báo lỗi :: Không có lỗi nào, chỉ có kết quả sai.
:::

:::hoi loi-2
In ra gì?
```
a = [3, 1, 2]
a = a.sort()
print(a)
```
- [ ] [1, 2, 3] :: `a.sort()` có sắp xếp thật, nhưng nó trả về `None`, rồi `a` bị gán bằng `None`.
- [x] None :: Mất luôn list. Viết `a.sort()` một mình, hoặc `a = sorted(a)`. Các method sửa tại chỗ như `append`, `reverse` cũng trả về `None`.
- [ ] [3, 1, 2] :: Tên `a` không còn chỉ tới list nào nữa.
:::

:::hoi loi-3
In ra gì?
```
t = (1, 2)
t[0] = 5
print(t)
```
- [ ] (5, 2) :: Tuple không cho sửa phần tử.
- [x] Báo TypeError :: Tuple không sửa được. Muốn đổi thì tạo tuple mới, ví dụ `(5, t[1])`.
- [ ] (1, 2) :: Python không im lặng bỏ qua, nó dừng chương trình.
:::

# 8. Bài tập
> Không dùng thư viện. Bài cuối yêu cầu sửa ngay trên list.

:::baitap bo-ke-trung chia-batch xoay-list
:::

# 9. Kiểm tra
> Nghĩ tới hàng ghế.

:::giaithich giai-thich
Vì sao `a.pop()` nhanh còn `a.pop(0)` thì chậm khi list rất dài?
- Các phần tử của list nằm liền nhau trong bộ nhớ.
- Bỏ phần tử cuối thì không ai phải di chuyển.
- Bỏ phần tử đầu thì mọi phần tử còn lại phải dịch lên một ô.
- Nếu cần thêm bớt ở đầu nhiều lần thì dùng `collections.deque`.
:::

:::hoi kt-1
In ra gì?
```
a = [1, 2, 3, 4, 5]
print(a[-2:])
```
- [ ] [1, 2, 3] :: Đó là `a[:-2]`, lấy từ đầu tới trước vị trí -2.
- [x] [4, 5] :: Bắt đầu từ phần tử thứ hai tính từ cuối, đi tới hết list.
- [ ] [4] :: Không ghi điểm cuối thì slice đi tới hết list.
:::
