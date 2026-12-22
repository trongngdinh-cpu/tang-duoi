---
title: Iterator và generator
phase: 1
order: 16
summary: Vòng for thật ra gọi next() liên tục. Và cách xử lý một tỷ dòng mà chỉ giữ một dòng trong bộ nhớ.
pattern: xử lý theo luồng, lười tính
needs: [comprehension-lambda, exception]
mainTask: doc-lo
videos:
  - id: bD05uGo_sVI
    title: "Python Tutorial: Generators - How to use them and the benefits you receive"
    range: Dài 11:14, xem cả video
    why: So sánh list với generator về bộ nhớ, có đo thật.
    ask: Vì sao gọi next() quá số lần thì báo lỗi?
sources:
  - title: Classes, mục Iterators và Generators
    url: https://docs.python.org/3/tutorial/classes.html
    note: for gọi iter() rồi next() tới khi gặp StopIteration, generator nhớ biến và chỗ đang đứng
    checked: "2026-12-22"
---

# 1. Hàm chạy tới đâu
> Có chữ `yield` là một chuyện khác hẳn.

:::hoi doan-1
In ra gì?
```
def f():
    print("a")
    yield 1
    print("b")

g = f()
print("c")
```
- [ ] a, c :: Gọi hàm có `yield` không chạy thân hàm. Nó chỉ tạo ra một generator.
- [x] c :: Thân hàm chưa chạy dòng nào, cho tới khi có ai đó gọi `next(g)` hoặc lặp qua nó.
- [ ] a, b, c :: Phải lặp hết generator thì mới in cả a và b.
:::

:::hoi nhac-1
Nhắc bài đa hình. In ra gì?
```
class A:
    def ten(self): return "A"
class B(A):
    pass
class C(A):
    def ten(self): return "C"
print("".join(x.ten() for x in [A(), B(), C()]))
```
- [x] AAC :: `B` không có `ten` nên dùng của `A`. `C` có riêng.
- [ ] ABC :: `B` không tự có tên mới, nó lấy method của class cha.
- [ ] AAA :: `C` đã viết lại `ten`.
:::

# 2. Quầy phục vụ theo yêu cầu
> List là nấu sẵn cả trăm bát phở. Generator là gọi bát nào nấu bát đó.

Nấu sẵn 100 bát thì tốn chỗ, và nếu chỉ có 3 khách thì phí 97 bát.

**Generator** là người đầu bếp: khách gọi (`next`) thì nấu một bát, đưa ra (`yield`), rồi **đứng yên tại chỗ** nhớ mình đang làm dở tới đâu. Khách gọi tiếp thì làm tiếp từ đó. Hết nguyên liệu thì báo hết (`StopIteration`).

`return` là làm xong, dọn quầy, đi về. `yield` là đưa ra một món rồi chờ.

# 3. Vì sao cần lười tính
> Dữ liệu lớn hơn RAM là chuyện thường ngày trong AI.

File 50 GB không nạp vào list được. Với generator, mỗi lúc chỉ có một dòng ở trong bộ nhớ, và bạn nối được nhiều bước với nhau: đọc dòng, lọc dòng hỏng, cắt từ, gom batch. Mỗi dòng chảy qua cả dây chuyền rồi mới tới dòng sau.

Bên dưới, `for x in a:` chỉ là:

1. `it = iter(a)`: xin một người đưa hàng.
2. Gọi `next(it)` lấy từng phần tử.
3. Gặp `StopIteration` thì dừng vòng lặp.

Vì thế list, dict, file, string, range, generator đều dùng được trong `for`.

# 4. Dừng rồi chạy tiếp
> Nhìn generator nhớ biến `n` và số dòng nó đang đứng.

:::lab
## yield
def dem(n):
    while n > 0:
        yield n
        n -= 1

g = dem(3)
a = next(g)
b = next(g)
print(a, b)
? 9 | 3 3 | 2 1
## Dây chuyền
def nguon():
    for x in [1, 2, 3]:
        yield x

def gap_doi(it):
    for x in it:
        yield x * 2

for y in gap_doi(nguon()):
    print(y)
    break
? 10 | 2, 4, 6 | 1
## Chỉ dùng được một lần
g = (x * x for x in [1, 2, 3])
a = sum(g)
b = sum(g)
print(a, b)
? 4 | 14 14 | 6 0
:::

`(x * x for x in ds)` với ngoặc **tròn** là generator viết gọn. Nó giống comprehension nhưng không tạo list.

Generator chỉ đi tới, không quay lại, và chỉ dùng được một lần. Cần duyệt nhiều lần thì đổi ra list hoặc tạo generator mới.

# 5. Tự code: gom batch từ một luồng
> Lần này nguồn không có `len` và không cắt slice được.

:::code doc-lo
:::

# 6. Trong AI: LLM nhả từng chữ
> Bạn thấy ChatGPT gõ từng chữ là vì đầu kia có một generator.

:::chay streaming.py
import sys

def model_gia(cau_hoi):
    """Mỗi lần next là model sinh thêm một token"""
    for tok in ["Hà", " Nội", " là", " thủ", " đô", "."]:
        yield tok

du = ""
for tok in model_gia("Thủ đô Việt Nam?"):
    du += tok
    print(repr(tok), "->", du)

mot_trieu = range(1_000_000)
print("list     :", sys.getsizeof([x * 2 for x in mot_trieu]) // 1000, "KB")
print("generator:", sys.getsizeof(x * 2 for x in mot_trieu), "byte")
:::

SDK của các hãng LLM cũng trả về một thứ lặp được khi bạn bật streaming. Người dùng thấy chữ đầu tiên sau nửa giây, thay vì ngồi chờ cả câu trả lời.

# 7. Lỗi hay gặp
> Cả hai đều do quên rằng generator chỉ đi một chiều.

:::hoi loi-1
In ra gì?
```
so = (x for x in [3, 1, 2])
lon = max(so)
print(lon, list(so))
```
- [ ] 3 [3, 1, 2] :: `max` đã đi hết generator rồi, không còn gì cho `list`.
- [x] 3 [] :: Không có lỗi nào báo, chỉ có list rỗng. Cần dùng lại thì cất vào list trước.
- [ ] Báo StopIteration :: `list()` xử lý StopIteration giúp bạn và trả về list rỗng.
:::

:::hoi loi-2
In ra gì?
```
def f(n):
    if n < 0:
        raise ValueError("n phải dương")
    yield n
g = f(-1)
print("ổn")
```
- [ ] Báo ValueError :: Thân hàm chưa chạy. Lỗi chỉ xảy ra khi gọi `next(g)`.
- [x] ổn :: Kiểm tra đầu vào trong generator bị hoãn tới lần `next` đầu tiên. Nếu cần báo ngay thì tách ra một hàm thường kiểm tra rồi trả về generator.
- [ ] -1 :: Không ai lấy giá trị nào ra khỏi `g`.
:::

:::hoi loi-3
In ra gì?
```
it = iter([1, 2])
next(it)
next(it)
next(it)
print("xong")
```
- [ ] xong :: Chỉ có 2 phần tử, lần `next` thứ ba không còn gì để đưa.
- [x] Báo StopIteration :: Vòng `for` tự hiểu tín hiệu này. Gọi `next` bằng tay thì phải tự lo, hoặc dùng `next(it, None)`.
- [ ] None :: Chỉ trả về None nếu bạn viết `next(it, None)`.
:::

# 8. Bài tập
> Cả ba đều phải dùng yield. Test có nguồn vô hạn để kiểm tra.

:::baitap dem-lui fibo-vo-han cua-so
:::

# 9. Kiểm tra
> Dùng hình ảnh quán phở nếu thích.

:::giaithich giai-thich
`yield` khác `return` ở những điểm nào?
- `return` kết thúc hàm, `yield` chỉ tạm dừng.
- Sau `yield`, hàm nhớ mọi biến và chỗ đang đứng, lần `next` sau chạy tiếp từ đó.
- Gọi hàm có `yield` thì được một generator, thân hàm chưa chạy.
- Nhờ vậy sinh ra từng giá trị khi cần, không phải giữ hết trong bộ nhớ.
:::

:::hoi kt-1
In ra gì?
```
def f():
    x = 0
    while True:
        x += 1
        yield x * 10
g = f()
next(g)
print(next(g))
```
- [ ] 10 :: Đó là lần `next` đầu tiên.
- [x] 20 :: Lần hai chạy tiếp từ sau `yield`, `x` thành 2.
- [ ] Chạy mãi không dừng :: `while True` không sao cả, vì mỗi lần `next` nó chỉ chạy tới `yield` rồi dừng.
:::
