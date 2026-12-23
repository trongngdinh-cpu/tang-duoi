---
title: Decorator
phase: 1
order: 17
summary: Dấu @ chỉ là cách viết gọn của một phép gán. Hiểu closure rồi thì decorator không còn bí ẩn.
pattern: hàm bọc hàm, memoization
needs: [comprehension-lambda, exception]
mainTask: dem-lan
videos:
  - id: FsAPt_9Bf3U
    title: "Python Tutorial: Decorators - Dynamically Alter The Functionality Of Your Functions"
    range: Dài 30:28, xem cả video
    why: Bắt đầu lại từ closure rồi mới tới dấu @, đúng thứ tự.
    ask: Vì sao hàm bọc phải nhận *args và **kwargs?
sources:
  - title: Tài liệu module functools
    url: https://docs.python.org/3/library/functools.html
    note: wraps giữ tên hàm gốc, cache và lru_cache cần đối số hash được
    checked: "2026-12-22"
---

# 1. Dấu @ làm gì
> Đọc từ trên xuống, thật chậm.

:::hoi doan-1
In ra gì?
```
def bao(f):
    print("bọc")
    return f

@bao
def chao():
    print("chào")

print("xong")
```
- [ ] xong :: Decorator chạy ngay lúc Python định nghĩa hàm `chao`, không chờ tới khi gọi.
- [x] bọc, xong :: `@bao` chạy ngay `chao = bao(chao)`. Còn thân của `chao` thì chưa ai gọi.
- [ ] bọc, chào, xong :: Không có dòng nào gọi `chao()`.
:::

:::hoi nhac-1
Nhắc bài generator. In ra gì?
```
g = (x for x in [1, 2, 3])
next(g)
print(sum(g))
```
- [ ] 6 :: Số 1 đã được lấy ra bởi `next`.
- [x] 5 :: Còn lại 2 và 3. Generator không quay lại từ đầu.
- [ ] 0 :: `next` chỉ lấy một phần tử.
:::

# 2. Gói quà
> Món quà bên trong không đổi, chỉ có thêm lớp giấy.

Bạn có một hộp quà. Người bán gói thêm giấy, thắt nơ. Người nhận bóc ra vẫn là món quà đó.

Decorator là một hàm **nhận một hàm, trả về một hàm khác** bọc bên ngoài. Hàm bọc làm thêm gì đó trước hoặc sau (ghi log, đo giờ, kiểm tra), rồi gọi hàm gốc.

Hai cách viết này giống hệt nhau:

```
@do_gio
def train():
    ...
```

```
def train():
    ...
train = do_gio(train)
```

Hiểu dòng cuối là hiểu decorator.

# 3. Vì sao không viết thẳng vào hàm
> Mười hàm cần đo giờ. Bạn có muốn chép 3 dòng vào cả mười không?

Đo giờ, ghi log, thử lại khi lỗi, nhớ kết quả, kiểm tra quyền: những việc này không phải là việc chính của hàm, nhưng hàm nào cũng cần. Viết lẫn vào thì việc chính bị chìm.

Decorator tách nó ra: viết một lần, gắn ở đâu cũng được, và nhìn một dòng `@...` là biết hàm này có thêm gì.

## Xây decorator từ con số không

Decorator khó vì gộp ba ý bạn đã học: hàm là object, hàm nhận hàm, và closure. Tách ra từng ý thì dễ.

:::chay ba_buoc.py
def chao():
    return "xin chào"
f = chao  #: **Ý 1.** Hàm là object. Không có ngoặc nên chỉ dán thêm nhãn `f` lên hàm.
print(f())  #: Gọi qua nhãn nào cũng như nhau.
def to_len(ham):  #: **Ý 2.** Nhận một hàm làm tham số.
    def boc():  #: **Ý 3.** Tạo một hàm mới ở bên trong. Nó nhớ được `ham` của bên ngoài, đó là closure.
        return ham().upper()  #: Gọi hàm gốc, rồi làm thêm việc của mình.
    return boc  #: Trả về hàm mới, **không gọi** nó. Thêm ngoặc ở đây là sai lầm phổ biến nhất.
chao = to_len(chao)  #: Gỡ nhãn `chao` khỏi hàm cũ, dán sang hàm bọc. Hàm cũ vẫn còn, `boc` đang giữ nó.
print(chao())
@to_len  #: Dòng này chỉ là cách viết gọn của `tam_biet = to_len(tam_biet)`, chạy ngay sau khi hàm được tạo.
def tam_biet():
    return "tạm biệt"
print(tam_biet())
:::

**Khi nào phần nào chạy?** Thân của `to_len` chạy đúng **một lần**, lúc gắn decorator. Thân của `boc` chạy **mỗi lần** bạn gọi hàm. Muốn nhớ gì qua nhiều lần gọi thì cất ở chỗ chỉ chạy một lần.

# 4. Theo dõi lớp bọc
> Tên `cong` trỏ tới hàm nào sau khi bọc?

:::lab
## Bọc bằng tay
def bao(f):
    def boc(x):
        print("trước")
        return f(x)
    return boc

def cong(x):
    return x + 1

cong = bao(cong)
print(cong(5))
? 11 | 6 | trước, 5
## Có nhớ
def nho(f):
    da = {}
    def boc(n):
        if n not in da:
            da[n] = f(n)
        return da[n]
    return boc

@nho
def cham(n):
    print("tính", n)
    return n * n

cham(4)
print(cham(4))
? 15 | tính 4, 16 | None
:::

Khuôn mẫu đầy đủ, dùng được cho mọi hàm:

```
from functools import wraps

def ten_decorator(f):
    @wraps(f)
    def boc(*args, **kwargs):
        # làm gì đó trước
        kq = f(*args, **kwargs)
        # làm gì đó sau
        return kq
    return boc
```

`*args, **kwargs` để nhận mọi kiểu tham số. `@wraps(f)` chép tên và docstring của hàm gốc sang, nếu không thì mọi hàm bị bọc đều tên là `boc`.

# 5. Tự code: đếm số lần gọi
> Hàm cũng là object, nên gắn được thuộc tính lên nó.

:::code dem-lan
:::

# 6. Trong AI: đo giờ và nhớ kết quả gọi API
> Gọi LLM vừa chậm vừa mất tiền. Hỏi lại câu cũ thì đừng gọi nữa.

:::chay nho_api.py
import time
from functools import wraps  #: `wraps` giúp hàm bọc giữ lại tên của hàm gốc.

def do_gio(f):  #: Decorator thứ nhất, nhận hàm gốc `f`.
    @wraps(f)  #: Chép tên và docstring của `f` sang `boc`.
    def boc(*args, **kwargs):  #: `*args` gom mọi đối số thường vào một tuple, `**kwargs` gom mọi đối số có tên vào một dict. Nhờ vậy bọc được mọi hàm.
        t = time.perf_counter()  #: Phần làm **trước** khi gọi hàm gốc.
        kq = f(*args, **kwargs)  #: Gọi hàm gốc. Dấu sao lần này là **rải** ra lại y như lúc nhận.
        print(f"  {f.__name__}{args} mất {(time.perf_counter() - t) * 1000:.0f} ms")  #: Phần làm **sau**.
        return kq  #: Nhớ trả kết quả lại. Quên dòng này thì hàm nào bị bọc cũng trả về `None`.
    return boc  #: Trả về hàm bọc, không có ngoặc.

def nho(f):  #: Decorator thứ hai: nhớ kết quả.
    da = {}  #: Chạy một lần lúc gắn, nên dict này sống suốt và được dùng chung cho mọi lần gọi.
    @wraps(f)
    def boc(cau):  #: Hàm này chỉ dùng cho hàm có một tham số.
        if cau not in da:  #: Câu mới thì mới phải gọi hàm gốc.
            da[cau] = f(cau)
        return da[cau]  #: Câu cũ thì lấy thẳng từ dict.
    return boc

@do_gio  #: Gắn từ dưới lên: `nho` bọc trước, `do_gio` bọc ngoài cùng.
@nho
def hoi_model(cau):
    time.sleep(0.15)  #: Đứng im 0.15 giây, giả làm đang chờ máy chủ trả lời.
    return f"trả lời cho '{cau}'"

print(hoi_model("RAG là gì?"))  #: Lần đầu mất khoảng 150 ms, lần sau gần như 0.
print(hoi_model("RAG là gì?"))
:::

Decorator gần hàm nhất được bọc trước. Ở đây `nho` nằm trong, `do_gio` nằm ngoài, nên đo được cả lần lấy từ bộ nhớ.

Bạn sẽ gặp `@app.get("/")` trong FastAPI, `@pytest.fixture` trong Pytest, `@torch.no_grad()` trong PyTorch. Tất cả là một ý này.

# 7. Lỗi hay gặp
> Lỗi đầu tiên là quên một chữ return.

:::hoi loi-1
In ra gì?
```
def bao(f):
    def boc(x):
        f(x)
    return boc
@bao
def gap_doi(x):
    return x * 2
print(gap_doi(4))
```
- [ ] 8 :: Hàm gốc có tính ra 8, nhưng `boc` không đưa kết quả đó ra.
- [x] None :: Thiếu `return f(x)` trong `boc`. Hàm bọc nuốt mất kết quả.
- [ ] Báo lỗi :: Không có lỗi nào, chỉ mất kết quả.
:::

:::hoi loi-2
In ra gì?
```
def bao(f):
    def boc():
        return f() + 1
    return boc()
@bao
def nam():
    return 5
print(nam)
```
- [x] 6 :: `return boc()` **gọi** hàm bọc rồi trả về con số 6. Tên `nam` giờ là số 6, không phải hàm. Phải là `return boc`, không có ngoặc.
- [ ] 5 :: `nam` đã bị thay bằng kết quả của `bao(nam)`.
- [ ] Báo lỗi :: Sẽ báo lỗi khi bạn gọi `nam()`, vì số 6 không gọi được.
:::

:::hoi loi-3
In ra gì?
```
from functools import cache
@cache
def tong(ds):
    return sum(ds)
print(tong([1, 2]))
```
- [ ] 3 :: `@cache` dùng đối số làm key của dict, mà list thì không làm key được.
- [x] Báo TypeError :: Thông báo là "unhashable type: 'list'". Đưa vào tuple thì được.
- [ ] None :: Python dừng trước khi kịp gọi hàm.
:::

# 8. Bài tập
> Bài khó là decorator có tham số, tức là ba tầng hàm.

:::baitap khong-am nho-ket-qua thu-lai-n
:::

# 9. Kiểm tra
> Viết lại bằng tay một decorator ra giấy trước khi trả lời.

:::giaithich giai-thich
`@bao` đặt trên `def f` thật ra làm gì? Vì sao cần closure?
- Nó tương đương với `f = bao(f)`, chạy ngay lúc định nghĩa hàm.
- `bao` trả về một hàm mới, tên `f` từ đó trỏ tới hàm mới.
- Hàm mới phải nhớ hàm gốc để gọi lại, dù `bao` đã chạy xong. Đó là closure.
- Người gọi không biết có lớp bọc, vẫn gọi `f(...)` như cũ.
:::

:::hoi kt-1
In ra gì?
```
def a(f):
    return lambda: "a" + f()
def b(f):
    return lambda: "b" + f()
@a
@b
def c():
    return "c"
print(c())
```
- [x] abc :: `b` bọc trước, `a` bọc ngoài cùng: `c = a(b(c))`. Gọi thì đi từ ngoài vào.
- [ ] bac :: Decorator gần hàm nhất nằm trong cùng.
- [ ] cba :: Mỗi lớp thêm chữ vào phía **trước** kết quả của lớp trong.
:::
