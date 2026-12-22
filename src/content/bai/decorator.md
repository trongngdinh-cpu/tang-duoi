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
from functools import wraps

def do_gio(f):
    @wraps(f)
    def boc(*args, **kwargs):
        t = time.perf_counter()
        kq = f(*args, **kwargs)
        print(f"  {f.__name__}{args} mất {(time.perf_counter() - t) * 1000:.0f} ms")
        return kq
    return boc

def nho(f):
    da = {}
    @wraps(f)
    def boc(cau):
        if cau not in da:
            da[cau] = f(cau)
        return da[cau]
    return boc

@do_gio
@nho
def hoi_model(cau):
    time.sleep(0.15)               # giả làm chờ mạng
    return f"trả lời cho '{cau}'"

print(hoi_model("RAG là gì?"))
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
