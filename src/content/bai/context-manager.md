---
title: Context manager
phase: 1
order: 19
summary: with làm gì phía sau, và vì sao mượn thứ gì thì phải chắc chắn trả lại, kể cả khi có lỗi.
pattern: mở và đóng tài nguyên
needs: [iterator-generator, decorator, class-object]
mainTask: tam-doi
videos:
  - id: "-aKFBoZpiqA"
    title: "Python Tutorial: Context Managers - Efficiently Managing Resources"
    range: "Xem cả video"
    why: "Viết cả hai cách, bằng class và bằng contextmanager, đúng như bước 4."
    ask: "Vì sao phải đặt yield trong try và finally?"
sources:
  - title: Tài liệu module contextlib
    url: https://docs.python.org/3/library/contextlib.html
    note: contextmanager cần đúng một yield, lỗi trong khối with được ném lại ngay tại yield
    checked: "2026-12-22"
  - title: Errors and Exceptions, mục Clean-up Actions
    url: https://docs.python.org/3/tutorial/errors.html
    note: finally luôn chạy, và with cho các object biết tự dọn
    checked: "2026-12-22"
---

# 1. Lỗi ở giữa, cửa có đóng không
> Hai dòng print nằm ở `__enter__` và `__exit__`.

:::hoi doan-1
In ra gì?
```
class Cua:
    def __enter__(self):
        print("mở")
    def __exit__(self, *loi):
        print("đóng")

try:
    with Cua():
        int("x")
except ValueError:
    print("lỗi")
```
- [ ] mở, lỗi :: `__exit__` vẫn chạy dù có lỗi trong khối. Đó là lý do `with` tồn tại.
- [x] mở, đóng, lỗi :: Lỗi xảy ra, Python đóng cửa trước, rồi mới cho lỗi đi tiếp lên trên.
- [ ] mở, lỗi, đóng :: Khối `with` nằm bên trong `try`, nên nó dọn xong rồi lỗi mới ra tới `except`.
:::

:::hoi nhac-1
Nhắc bài decorator. In ra gì?
```
def hai_lan(f):
    def boc(x):
        return f(f(x))
    return boc
@hai_lan
def cong(x):
    return x + 3
print(cong(1))
```
- [ ] 4 :: Hàm bọc gọi hàm gốc hai lần.
- [x] 7 :: 1 + 3 = 4, rồi 4 + 3 = 7.
- [ ] 8 :: Mỗi lần cộng 3, không phải nhân đôi.
:::

# 2. Mượn sách thư viện
> Ký mượn khi vào, trả sách khi ra. Kể cả khi có cháy.

Một số thứ phải mượn rồi trả: file đang mở, kết nối database, khóa giữa các luồng, bộ nhớ GPU. Quên trả thì lần đầu không sao, tới lần thứ một nghìn chương trình chết vì hết chỗ.

`with` là người thủ thư đứng ở cửa. Bạn vào thì họ đưa sách (`__enter__`). Bạn ra **bằng bất cứ cách nào**, đi bình thường, `return` giữa chừng hay có lỗi, họ đều thu lại sách (`__exit__`).

C++ có ý tương tự: object bị hủy khi ra khỏi `{ }` và destructor tự chạy. Python không biết chắc lúc nào object bị hủy, nên cần `with` để nói rõ.

# 3. Vì sao không dùng try finally cho xong
> Dùng được. Nhưng người gọi phải nhớ viết mỗi lần.

```
f = open("a.txt")
try:
    ...
finally:
    f.close()
```

Đoạn này đúng, nhưng phải viết lại ở mọi chỗ mở file. Context manager viết phần dọn **một lần**, và người dùng chỉ còn một dòng `with`.

Có hai cách tạo:

- Viết class có `__enter__` và `__exit__`.
- Viết một generator có đúng một `yield`, gắn `@contextmanager`. Trước `yield` là phần mở, sau `yield` là phần dọn.

## `with` dịch ra thành gì

`with X as f:` tương đương với bốn việc:

1. Tính `X`, ra một object, gọi là context manager.
2. Gọi `__enter__()` của nó. Giá trị trả về được dán nhãn `f`.
3. Chạy phần thụt vào.
4. Dù phần thụt vào kết thúc kiểu gì, gọi `__exit__(...)`.

:::chay cua_ra_vao.py
class Phong:
    def __enter__(self):  #: Chạy lúc vào.
        print("mở cửa")
        return "chìa khóa"  #: Thứ này được dán nhãn sau chữ `as`.
    def __exit__(self, loai, loi, vet):  #: Chạy lúc ra. Ba tham số nói về lỗi: loại gì, lỗi gì, xảy ra ở đâu. Không có lỗi thì cả ba là `None`.
        print("đóng cửa, lỗi:", loi)  #: Không trả về gì tức là `None`, nghĩa là "lỗi cứ đi tiếp".
with Phong() as k:  #: Tạo object, gọi `__enter__`, `k` nhận `"chìa khóa"`.
    print("đang dùng", k)
print("---")
try:
    with Phong():  #: Không cần `as` nếu không dùng tới giá trị đó.
        int("abc")  #: Nổ lỗi giữa chừng.
        print("dòng này không chạy")
except ValueError:  #: Cửa đã đóng xong rồi lỗi mới ra tới đây.
    print("bắt được lỗi ở ngoài")
:::

Nhìn phần in ra: "đóng cửa" xuất hiện **cả hai lần**. Đó là lời hứa của `with`.

Cách viết bằng `@contextmanager` ngắn hơn. Thân hàm chia làm đôi ở chữ `yield`: nửa trên là `__enter__`, nửa dưới là `__exit__`. Phải đặt `yield` trong `try ... finally`, vì lỗi trong khối `with` sẽ được ném vào **đúng dòng `yield`**. Không có `finally` thì nửa dưới bị bỏ qua.

# 4. Đi vào rồi đi ra
> Cách thứ hai dùng lại generator và decorator của hai bài trước.

:::lab
## Class
class Tam:
    def __init__(self, d, k, v):
        self.d, self.k, self.v = d, k, v
    def __enter__(self):
        self.cu = self.d[self.k]
        self.d[self.k] = self.v
        return self.d
    def __exit__(self, *loi):
        self.d[self.k] = self.cu

cau_hinh = {"nhiet": 1}
with Tam(cau_hinh, "nhiet", 0) as c:
    print(c["nhiet"])
print(cau_hinh["nhiet"])
? 13 | 1 | None
? 14 | 0 | None
## Generator
from contextlib import contextmanager

@contextmanager
def khoi(ten):
    print("mở", ten)
    try:
        yield ten.upper()
    finally:
        print("đóng", ten)

with khoi("a") as x:
    print(x)
? 12 | a | mở a
:::

Thứ đứng sau `as` là giá trị `__enter__` trả về, hoặc giá trị được `yield`. Nó không nhất thiết là chính object trong `with`.

`__exit__` nhận ba tham số nói về lỗi (đều là `None` nếu không có lỗi). Nếu nó trả về `True` thì lỗi bị **nuốt**. Bình thường đừng trả về gì.

# 5. Tự code: đổi tạm rồi trả lại
> Rất hay dùng khi viết test.

:::code tam-doi
:::

# 6. Trong AI: đo giờ, và tắt tính gradient
> `with torch.no_grad():` là một context manager đổi tạm một công tắc.

:::chay cong_tac.py
import time
from contextlib import contextmanager  #: Công cụ biến một generator thành context manager.

TINH_GRADIENT = True  #: Công tắc chung của cả chương trình. PyTorch cũng có một công tắc như vậy.

@contextmanager  #: Hàm bên dưới có đúng một `yield`.
def no_grad():  #: Tên giống hàm thật trong PyTorch.
    global TINH_GRADIENT  #: Báo rằng sắp gán cho biến ở ngoài hàm.
    cu, TINH_GRADIENT = TINH_GRADIENT, False  #: Nhớ giá trị cũ rồi mới tắt. Vế phải tính trước nên `cu` nhận đúng giá trị cũ.
    try:  #: Từ đây trở đi có thể có lỗi.
        yield  #: Nhường cho phần thụt vào của `with` chạy.
    finally:  #: Dù có lỗi hay không cũng trả công tắc về **giá trị cũ**, chứ không phải về `True`. Nhờ vậy lồng hai lớp `no_grad` vẫn đúng.
        TINH_GRADIENT = cu

@contextmanager  #: Context manager thứ hai, để đo giờ.
def do_gio(ten):
    t = time.perf_counter()  #: Bấm đồng hồ lúc vào.
    try:
        yield
    finally:  #: In ra lúc ra.
        print(f"{ten}: {(time.perf_counter() - t) * 1000:.0f} ms")

print("lúc train     :", TINH_GRADIENT)
with no_grad(), do_gio("dự đoán"):  #: Mở hai cái cùng lúc, đóng theo thứ tự ngược lại.
    print("lúc dự đoán   :", TINH_GRADIENT)
    sum(i * i for i in range(300_000))  #: Việc giả để có gì mà đo.
print("quay lại train:", TINH_GRADIENT)  #: Công tắc đã tự bật lại.
:::

Khi chỉ dự đoán, không cần nhớ các bước để tính gradient. Tắt đi thì nhanh hơn và đỡ tốn bộ nhớ. Quên bật lại thì model ngừng học mà không báo gì, nên phải để `with` lo.

# 7. Lỗi hay gặp
> Lỗi đầu rất hay gặp khi viết bằng generator.

:::hoi loi-1
In ra gì?
```
from contextlib import contextmanager
@contextmanager
def muon():
    print("mượn")
    yield
    print("trả")
try:
    with muon():
        1 / 0
except ZeroDivisionError:
    print("lỗi")
```
- [ ] mượn, trả, lỗi :: Lỗi được ném ngay tại dòng `yield`, nên dòng sau nó không chạy.
- [x] mượn, lỗi :: Không trả lại! Phải bọc `yield` trong `try ... finally`.
- [ ] mượn, lỗi, trả :: Generator đã dừng ở `yield` vì lỗi, không ai chạy tiếp nó.
:::

:::hoi loi-2
In ra gì?
```
with open("x.txt", "w") as f:
    f.write("a")
f.write("b")
print("xong")
```
- [ ] xong :: Tên `f` vẫn còn, nhưng file đã đóng.
- [x] Báo ValueError :: Thông báo là "I/O operation on closed file". `with` không tạo scope mới như `{ }` của C++, nên tên `f` vẫn sống, chỉ có file là đã đóng.
- [ ] ab :: Lần ghi thứ hai không thành công.
:::

:::hoi loi-3
In ra gì?
```
class Nuot:
    def __enter__(self): return self
    def __exit__(self, *loi): return True
with Nuot():
    print(khong_co)
print("xong")
```
- [x] xong :: `__exit__` trả về `True` nên NameError bị nuốt, không ai biết. Giống `except: pass`, chỉ nuốt lỗi khi thật sự cố ý.
- [ ] Báo NameError :: Sẽ như vậy nếu `__exit__` không trả về gì.
- [ ] None :: Dòng print đầu bị lỗi trước khi in được gì.
:::

# 8. Bài tập
> Bài khó là ý tưởng transaction của database.

:::baitap ghi-moc bo-qua-loi giao-dich
:::

# 9. Kiểm tra
> Nghĩ ra một ví dụ mượn và trả của bạn.

:::giaithich giai-thich
`with` bảo đảm điều gì mà viết hai dòng mở và đóng bình thường thì không?
- Phần dọn luôn chạy khi ra khỏi khối, dù ra bằng cách nào.
- Có lỗi hoặc return ở giữa thì hai dòng viết thường sẽ bị nhảy qua mất dòng đóng.
- Phần dọn được viết một lần, người dùng không phải nhớ.
- Lỗi vẫn đi tiếp lên trên sau khi dọn xong, không bị giấu đi.
:::

:::hoi kt-1
In ra gì?
```
class A:
    def __enter__(self):
        return 5
    def __exit__(self, *loi):
        print("ra")
with A() as x:
    print(x)
```
- [x] 5 ra :: `x` nhận giá trị `__enter__` trả về, không phải object `A`.
- [ ] ra 5 :: `__exit__` chạy sau khi thân khối xong.
- [ ] None ra :: `__enter__` có trả về 5.
:::
