---
title: Đệ quy
phase: 1
order: 10
summary: Hàm gọi chính nó. Nhìn các lần gọi chồng lên nhau rồi lần lượt trả kết quả về.
pattern: đệ quy, ghi nhớ
needs: [ham-scope]
mainTask: giai-thua
videos:
  - id: "ngCos392W4w"
    title: "5 Simple Steps for Solving Any Recursive Problem"
    channel: Reducible
    range: "Xem cả video, dừng lại tự làm trước mỗi ví dụ"
    why: "Dạy cách nghĩ ra bước rút nhỏ, phần khó nhất của đệ quy."
    ask: "Bước nào trong năm bước giúp bạn tìm ra quan hệ giữa bài lớn và bài nhỏ?"
pcc: Chương 8, functions | Sách không dạy đệ quy riêng. Đọc lại phần return cho chắc.
books:
  - title: Grokking Algorithms, bản 2
    author: Aditya Bhargava
    part: Chương 3, recursion
    why: Phần vẽ call stack rất dễ hiểu.
    url: https://www.manning.com/books/grokking-algorithms-second-edition
sources:
  - title: More Control Flow Tools, mục Defining Functions
    url: https://docs.python.org/3/tutorial/controlflow.html
    note: Mỗi lần gọi hàm có một bảng tên riêng, kể cả khi hàm gọi chính nó
    checked: "2026-12-22"
---

# 1. Hàm gọi chính nó
> Chạy bằng tay, viết ra giấy từng lần gọi.

:::hoi doan-1
In ra gì?
```
def dem(n):
    if n == 0:
        return
    print(n)
    dem(n - 1)
dem(3)
```
- [ ] 3 :: Sau khi in 3, hàm gọi tiếp `dem(2)`, rồi `dem(1)`.
- [x] 3 2 1 :: Mỗi lần gọi in một số rồi gọi lần sau với số nhỏ hơn. Tới 0 thì dừng.
- [ ] 1 2 3 :: `print` đứng **trước** lời gọi đệ quy nên số lớn in trước. Đảo hai dòng thì ra 1 2 3.
:::

:::hoi nhac-1
Nhắc bài hàm. In ra gì?
```
def f(x):
    x = x + 1
    return x
x = 1
f(x)
print(x)
```
- [x] 1 :: `x` trong hàm là tên riêng, và kết quả trả về không được giữ lại. Muốn đổi thì viết `x = f(x)`.
- [ ] 2 :: Hàm trả về 2 nhưng không ai nhận.
- [ ] Báo lỗi :: `x` trong hàm là tham số nên đã có giá trị, không bị UnboundLocalError.
:::

# 2. Hỏi người đứng trước
> Bạn đứng trong một hàng dài và muốn biết mình đứng thứ mấy.

Bạn không cần đếm cả hàng. Hỏi người ngay trước: "Bạn đứng thứ mấy?" Người đó cũng không biết, nên lại hỏi người trước nữa. Cứ thế tới người đầu hàng, người này trả lời ngay: "Tôi thứ nhất". Câu trả lời truyền ngược về, mỗi người cộng thêm 1.

Đệ quy là đúng như vậy, gồm hai phần:

- **Trường hợp dừng** (base case): người đầu hàng, biết ngay đáp án.
- **Bước rút nhỏ**: hỏi cùng câu đó với bài toán nhỏ hơn, rồi làm thêm một chút.

# 3. Vì sao không dùng vòng lặp cho xong
> Có những dữ liệu mà vòng lặp rất khó đi hết.

Đếm từ 1 tới n thì vòng lặp gọn hơn. Nhưng thử nghĩ tới thư mục: trong thư mục có file và thư mục con, trong thư mục con lại có thư mục con. Bạn không biết trước nó sâu bao nhiêu tầng nên không biết viết bao nhiêu vòng lặp lồng nhau.

Với đệ quy: "Dung lượng của một thư mục là tổng các file, cộng dung lượng của từng thư mục con". Câu tiếng Việt đó chính là code.

Cây, đồ thị, JSON lồng nhau, biểu thức toán đều có dạng này: **bên trong nó có thứ giống hệt nó**.

## Vì sao một hàm gọi được chính nó

Nghe như vòng lẩn quẩn, nhưng nhớ lại bài trước: **mỗi lần gọi là một căn phòng mới**. `giai_thua(3)` gọi `giai_thua(2)` không phải là quay lại phòng cũ. Nó mở thêm một phòng khác, có `n` riêng bằng 2. Phòng cũ đứng chờ, `n` của nó vẫn là 3.

Các phòng đang chờ xếp chồng lên nhau, gọi là **call stack**. Phòng mở sau thì xong trước.

## Cách nghĩ khi viết đệ quy

Đừng cố chạy hết các tầng trong đầu. Chỉ trả lời ba câu:

1. **Bài nhỏ nhất** là gì, và đáp án của nó? Đây là trường hợp dừng.
2. Giả sử hàm **đã làm đúng** với bài nhỏ hơn. Tôi dùng kết quả đó thế nào?
3. Mỗi lần gọi có chắc chắn tiến **gần hơn** tới bài nhỏ nhất không?

:::chay dem_nguoc.py
def tong(ds):  #: Bài toán: cộng mọi số trong list, không dùng vòng lặp.
    if not ds:  #: Câu 1. Bài nhỏ nhất là list rỗng.
        return 0  #: Tổng của "không có gì" là 0. Thiếu hai dòng này thì hàm gọi mãi không dừng.
    dau, con_lai = ds[0], ds[1:]  #: Tách ra phần tử đầu và phần còn lại. `con_lai` ngắn hơn `ds` đúng một phần tử, đó là câu 3.
    return dau + tong(con_lai)  #: Câu 2. **Tin** rằng `tong(con_lai)` trả về đúng, chỉ việc cộng thêm phần tử đầu.
print(tong([4, 7, 2]))  #: Thật ra là 4 + (7 + (2 + 0)). Các phép cộng chỉ được làm khi quay **về**.
:::

Hàm này để học thôi. `ds[1:]` chép lại list ở mỗi tầng nên chậm, và list dài hơn khoảng 1000 phần tử sẽ quá giới hạn tầng. Đi dọc một list thì dùng vòng lặp.

# 4. Nhìn các lần gọi chồng lên nhau
> Cột Tên cao dần khi gọi vào, thấp dần khi trả về.

:::lab
## Giai thừa
def gt(n):
    if n == 1:
        return 1
    truoc = gt(n - 1)
    return n * truoc

print(gt(4))
? 5.2 return "Lần gọi này có n = 3 và truoc = 2. Nó trả về bao nhiêu?" | 3 | 24
## Tổng list lồng
def tong(ds):
    s = 0
    for x in ds:
        if isinstance(x, list):
            s += tong(x)
        else:
            s += x
    return s

print(tong([1, [2, 3], 4]))
? 10 | 5 | 9
## In khi quay về
def di(n):
    if n == 0:
        return
    di(n - 1)
    print(n)

di(3)
? 5 | 3 | 0
:::

Mỗi lần gọi giữ một khung riêng trong bộ nhớ, nên đệ quy sâu tốn bộ nhớ. Python đặt giới hạn mặc định khoảng 1000 tầng. Quá mức đó nó báo `RecursionError`, còn C++ thì chương trình chết vì stack overflow.

# 5. Tự code: giai thừa
> Viết hai phần: khi nào dừng, và rút nhỏ thế nào.

:::code giai-thua
:::

# 6. Trong AI: ghi nhớ để khỏi tính lại
> Cùng một ý với KV cache của LLM: đã tính rồi thì đừng tính lại.

:::chay ghi_nho.py
from functools import cache  #: Lấy riêng `cache` từ hộp `functools`. Nó là thứ bọc quanh một hàm để nhớ kết quả.

goi = 0  #: Biến đếm ở ngoài hàm, để biết hàm bị gọi bao nhiêu lần.
def fib(n):  #: Dãy Fibonacci: số sau bằng tổng hai số trước, 0, 1, 1, 2, 3, 5...
    global goi  #: Báo rằng `goi` ở dòng dưới là cái ở **ngoài**. Thiếu dòng này, Python coi `goi` là tên cục bộ và báo lỗi khi cộng.
    goi += 1  #: Mỗi lần vào hàm thì đếm thêm một.
    return n if n < 2 else fib(n - 1) + fib(n - 2)  #: `n` là 0 hoặc 1 thì trả về luôn, đó là trường hợp dừng. Còn lại thì gọi **hai** lần. Mỗi tầng tách làm hai nên số lần gọi tăng rất nhanh.

print("fib(22) =", fib(22), "sau", goi, "lần gọi")  #: Hơn 57 nghìn lần gọi cho một con số nhỏ.

goi_nhanh = 0
@cache  #: Gắn trí nhớ cho hàm bên dưới: lần đầu gặp `n` thì tính rồi cất, lần sau gặp lại thì lấy ra luôn.
def fib_nho(n):  #: Thân hàm y hệt bản trên. Chỉ khác đúng dòng `@cache`.
    global goi_nhanh
    goi_nhanh += 1
    return n if n < 2 else fib_nho(n - 1) + fib_nho(n - 2)

print("fib_nho(22) =", fib_nho(22), "sau", goi_nhanh, "lần gọi")  #: Mỗi `n` từ 0 tới 22 chỉ tính đúng một lần, nên 23 lần gọi.
:::

`fib(22)` tính đi tính lại `fib(2)` hàng nghìn lần. `@cache` cất kết quả của mỗi `n` vào một dict. Khi LLM viết từng token, nó cũng cất lại phần đã tính cho các token trước. Bài Decorator sẽ tự viết `@cache`.

# 7. Lỗi hay gặp
> Hầu hết lỗi đệ quy đến từ hai chỗ này.

:::hoi loi-1
In ra gì?
```
def f(n):
    if n == 0:
        return 0
    return 1 + f(n - 2)
print(f(3))
```
- [ ] 2 :: Đi qua 3, 1, rồi -1. Nó nhảy qua số 0 nên không dừng.
- [ ] 1 :: Phải có một lần gọi nào đó chạm đúng `n == 0` thì mới ra số.
- [x] Báo RecursionError :: 3, 1, -1, -3... không bao giờ đúng bằng 0. Điều kiện dừng nên là `n <= 0`.
:::

:::hoi loi-2
In ra gì?
```
def tong(n):
    if n == 0:
        return 0
    n + tong(n - 1)
print(tong(3))
```
- [ ] 6 :: Có tính nhưng không trả về.
- [ ] None :: Gần đúng: lần gọi `tong(1)` trả về None. Nhưng `tong(2)` cộng 2 với None đó nên lỗi ngay.
- [x] Báo TypeError :: Quên `return` ở dòng cuối, nên `tong(1)` trả về None, rồi `2 + None` báo lỗi. Thấy lỗi có chữ NoneType thì hãy nghĩ tới quên return.
:::

# 8. Bài tập
> Bài khó cần ghi nhớ, nếu không sẽ chạy quá lâu.

:::baitap luy-thua tong-long cau-thang
:::

# 9. Kiểm tra
> Vẽ ra giấy nếu cần.

:::giaithich giai-thich
Khi `gt(4)` chạy, vì sao phép nhân đầu tiên được thực hiện lại là `2 * 1` chứ không phải `4 * 3`?
- `gt(4)` cần kết quả của `gt(3)` nên phải chờ.
- Các lần gọi chồng lên nhau tới khi gặp trường hợp dừng `gt(1)`.
- `gt(1)` trả về trước, nên `gt(2)` là lần nhân đầu tiên.
- Kết quả đi ngược từ lần gọi sâu nhất về lần gọi đầu.
:::

:::hoi kt-1 tay
Hàm đệ quy bắt buộc phải có gì để không chạy mãi?
- [ ] Một vòng lặp ở bên trong :: Không cần. Nhiều hàm đệ quy không có vòng lặp nào.
- [x] Trường hợp dừng, và mỗi lần gọi phải tiến gần tới nó :: Thiếu vế nào cũng hỏng. Câu loi-1 có trường hợp dừng nhưng lại nhảy qua nó.
- [ ] Một biến toàn cục để đếm số lần gọi, quá nhiều thì tự dừng lại :: Không cần và cũng không nên. Tham số đã mang đủ thông tin.
:::
