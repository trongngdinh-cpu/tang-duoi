---
title: Hàm và scope
phase: 1
order: 8
summary: Tên trong hàm sống ở đâu, Python tìm một tên theo thứ tự nào, và cái bẫy tham số mặc định.
pattern: call stack, closure
needs: [list-tuple]
mainTask: tinh-tien
videos:
  - id: 9Os0o3wzS_I
    title: "Python Tutorial for Beginners 8: Functions"
    range: Dài 21:48, xem cả video
    why: Giải thích tham số, *args và **kwargs bằng ví dụ ngắn.
    ask: "*args trong hàm có kiểu gì?"
  - id: QVdf0LgmICw
    title: "Python Tutorial: Variable Scope - Understanding the LEGB rule and global/nonlocal statements"
    range: Dài 20:59, xem cả video
    why: Đúng nội dung bước 4, có thêm ví dụ.
    ask: Bốn chữ L, E, G, B là gì?
pcc: Chương 8, functions | Phần truyền list vào hàm rất đáng đọc.
sources:
  - title: More Control Flow Tools, mục Defining Functions
    url: https://docs.python.org/3/tutorial/controlflow.html
    note: Mỗi lần gọi có bảng tên riêng, giá trị mặc định chỉ được tính một lần khi định nghĩa hàm
    checked: "2026-12-22"
---

# 1. Hai tên x
> Cùng một chữ, có phải cùng một thứ?

:::hoi doan-1
In ra gì?
```
x = 1
def f():
    x = 5
f()
print(x)
```
- [ ] 5 :: `x = 5` trong hàm tạo ra một tên `x` riêng của lần gọi đó, không đụng tới `x` ở ngoài.
- [x] 1 :: Gán ở trong hàm là tạo tên mới trong hàm. Hàm chạy xong thì tên đó biến mất.
- [ ] Báo lỗi :: Hai tên trùng nhau ở hai nơi khác nhau là chuyện bình thường.
:::

:::hoi nhac-1
Nhắc bài dict. In ra gì?
```
d = {"a": 1}
d["b"] = d.get("c", 7)
print(d["b"])
```
- [ ] None :: `.get` có tham số thứ hai nên trả về nó khi không có key.
- [x] 7 :: Không có key `"c"` nên lấy giá trị thay thế là 7.
- [ ] Báo lỗi :: `.get` không báo lỗi khi thiếu key, `d["c"]` thì mới báo.
:::

# 2. Phòng làm việc tạm
> Mỗi lần gọi hàm là mở một căn phòng mới.

Gọi hàm giống như giao việc cho một người và đưa họ vào phòng riêng. Bạn đưa đồ qua cửa (tham số). Họ bày bút giấy trong phòng (tên trong hàm). Xong việc, họ đưa kết quả ra (`return`) và căn phòng được dọn sạch.

Gọi hàm lần nữa là một căn phòng **mới**. Không có gì sót lại từ lần trước.

Người trong phòng nhìn ra ngoài cửa sổ được: họ **đọc** được tên ở ngoài. Nhưng khi họ viết `x = 5`, họ viết lên bảng **trong phòng**.

# 3. Vì sao tách ra thành hàm
> Không phải để ngắn code, mà để đầu bạn bớt phải nhớ.

- Đọc `tinh_thue(gia)` là hiểu, không cần đọc ruột của nó.
- Sửa một chỗ, mọi nơi gọi đều được sửa.
- Test được riêng từng phần, như các bài tập ở web này.

Python cho gọi hàm rất linh hoạt:

| Viết khi định nghĩa | Cho phép gọi |
|---|---|
| `def f(a, b=2)` | `f(1)`, `f(1, 5)`, `f(1, b=5)` |
| `def f(*args)` | `f(1, 2, 3)`, bên trong `args` là tuple |
| `def f(**kwargs)` | `f(x=1, y=2)`, bên trong `kwargs` là dict |

Không viết `return` thì hàm trả về `None`.

## Một hàm gồm những gì

:::chay ham_dau_tien.py
def chao(ten, loi="Xin chào"):  #: `def` tạo hàm. `ten` và `loi` là **tham số** (*parameter*): chỗ trống chờ người gọi điền. `loi` có sẵn giá trị mặc định nên không điền cũng được.
    """Ghép một câu chào"""  #: Docstring: một câu nói hàm làm gì. Gõ `help(chao)` là thấy.
    cau = f"{loi}, {ten}!"  #: `cau` là tên **cục bộ** (*local*): chỉ sống trong lần gọi này.
    return cau  #: Đưa kết quả ra cho người gọi rồi kết thúc. Dòng nào nằm sau `return` cũng không chạy nữa.
a = chao("Trọng")  #: **Gọi** hàm. `"Trọng"` là **đối số** (*argument*), được dán nhãn `ten`. Kết quả trả về được dán nhãn `a`.
print(a)
print(chao("Linh", loi="Chào buổi sáng"))  #: Ghi rõ tên tham số thì người đọc hiểu ngay, và không sợ nhầm thứ tự.
print(chao)  #: Không có ngoặc thì **không** gọi. Đây là bản thân cái hàm, cũng là một object.
:::

## `return` khác `print`

Đây là chỗ người mới nhầm nhiều nhất:

- `print` đưa chữ ra **màn hình** cho người xem. Chương trình không dùng lại được chữ đó.
- `return` đưa giá trị cho **đoạn code đã gọi**. Có thể cất, tính tiếp, hoặc in.

Hàm chỉ có `print` thì `x = ham()` sẽ cho `x` là `None`. Quy tắc: hàm tính toán thì `return`, để người gọi tự quyết định có in hay không.

# 4. Nhìn các căn phòng
> Cột Tên có nhiều khung. Khung dưới cùng là hàm đang chạy.

:::lab
## Gọi lồng nhau
def nhan_doi(n):
    return n * 2

def tinh(a):
    b = nhan_doi(a)
    return b + 1

print(tinh(5))
? 6 return | 10 | 6
## Sửa hay gán lại
def sua(ds):
    ds.append(9)

def gan(ds):
    ds = [0]

a = [1]
sua(a)
gan(a)
print(a)
? 10 | [0] | [1]
## Mặc định dùng chung
def them(x, ds=[]):
    ds.append(x)
    return ds

a = them(1)
b = them(2)
print(a, b)
? 7 | [1] [2] | [1] [1, 2]
## Hàm nhớ được
def tao_cong(n):
    def cong(x):
        return x + n
    return cong

cong5 = tao_cong(5)
print(cong5(10))
? 7 | 10 | Báo lỗi
:::

Python tìm một tên theo thứ tự **LEGB**: trong hàm (Local), hàm bao ngoài (Enclosing), cả file (Global), rồi tới tên có sẵn của Python (Built-in) như `print`.

Chương trình cuối là **closure**: hàm `cong` mang theo `n` dù `tao_cong` đã chạy xong. Bài Decorator dựa hoàn toàn vào điều này.

## Vì sao đừng dùng list làm giá trị mặc định

Dòng `def them(x, ds=[])` chỉ chạy **một lần**, lúc tạo hàm. List rỗng đó được tạo đúng một cái và cất vào trong hàm. Mỗi lần gọi mà không đưa `ds`, bạn dùng lại **chính list đó**, còn nguyên đồ của lần trước.

Cách viết đúng: để mặc định là `None`, rồi tạo list mới trong thân hàm:

```
def them(x, ds=None):
    if ds is None:
        ds = []
    ds.append(x)
    return ds
```

Dòng trong thân hàm chạy lại ở **mỗi** lần gọi, nên lần nào cũng có list mới.

# 5. Tự code: tính tiền
> Tập dùng tham số có giá trị mặc định.

:::code tinh-tien
:::

# 6. Trong AI: hàm nhận hàm
> Đổi cách tính mà không phải sửa vòng lặp.

:::chay ham_nhan_ham.py
def relu(x):  #: Hàm kích hoạt nổi tiếng nhất trong deep learning: số dương giữ nguyên, số âm thành 0.
    return x if x > 0 else 0  #: `A if điều_kiện else B`: điều kiện đúng thì lấy A, sai thì lấy B.

def leaky(x, he_so=0.1):  #: Bản cải tiến: số âm không bị xóa hẳn mà chỉ thu nhỏ còn một phần mười.
    return x if x > 0 else he_so * x

def lop(dau_vao, kich_hoat):  #: `kich_hoat` là một tham số bình thường, nhưng thứ được đưa vào là một **hàm**.
    """Áp một hàm kích hoạt lên mọi giá trị"""
    return [kich_hoat(x) for x in dau_vao]  #: Gọi hàm vừa nhận cho từng số. `lop` không biết và không cần biết đó là hàm nào.

x = [-2, -0.5, 0, 3]
print("relu :", lop(x, relu))  #: Đưa vào `relu`, **không có ngoặc**. Viết `relu()` là gọi nó ngay tại đây, và sẽ báo lỗi vì thiếu `x`.
print("leaky:", lop(x, leaky))  #: Đổi cách tính chỉ bằng cách đưa hàm khác. `lop` không phải sửa một chữ.
:::

Trong Python, hàm cũng là một object: gán cho tên khác, cất vào list, đưa vào hàm khác đều được. PyTorch dùng điều này khắp nơi: bạn đưa hàm loss, hàm kích hoạt, hàm gộp batch vào như đưa một con số.

# 7. Lỗi hay gặp
> Cái đầu tiên từng làm khổ cả người viết Python lâu năm.

:::hoi loi-1
In ra gì?
```
def ghi(x, so=[]):
    so.append(x)
    return so
ghi("a")
print(ghi("b"))
```
- [ ] ['b'] :: Bạn nghĩ mỗi lần gọi có list mới. Thật ra `[]` chỉ được tạo **một lần**, lúc định nghĩa hàm.
- [x] ['a', 'b'] :: Hai lần gọi dùng chung một list. Cách viết đúng: `so=None`, rồi trong hàm `if so is None: so = []`.
- [ ] ['b', 'a'] :: Thứ tự thêm vào là a trước, b sau.
:::

:::hoi loi-2
In ra gì?
```
dem = 0
def tang():
    dem = dem + 1
tang()
print(dem)
```
- [ ] 1 :: Muốn sửa `dem` ở ngoài thì phải khai báo `global dem`. Nhưng tốt hơn là trả về giá trị mới.
- [ ] 0 :: Sẽ ra 0 nếu dòng trong hàm là `dem = 1`. Ở đây nó còn đọc `dem` trước khi gán.
- [x] Báo UnboundLocalError :: Có dấu `=` nên Python coi `dem` là tên trong hàm. Vế phải đọc nó khi nó chưa có gì.
:::

:::hoi loi-3
In ra gì?
```
def cong(a, b):
    print(a + b)
kq = cong(1, 2)
print(kq)
```
- [ ] 3 :: Có hai lần in: một lần trong hàm, một lần ở ngoài.
- [ ] 3 3 :: Hàm chỉ in chứ không trả về, nên `kq` không phải là 3.
- [x] 3 None :: `print` đưa chữ ra màn hình, `return` đưa giá trị cho người gọi. Thiếu `return` thì người gọi nhận `None`.
:::

# 8. Bài tập
> Bài giữa yêu cầu sửa đúng cái bẫy ở trên.

:::baitap trung-binh so-tay may-dem
:::

# 9. Kiểm tra
> Đây cũng là câu phỏng vấn Python quen thuộc.

:::giaithich giai-thich
Vì sao không nên viết `def f(x, ds=[])`? Sửa thế nào?
- Giá trị mặc định được tạo một lần khi Python chạy dòng `def`.
- Mọi lần gọi không truyền `ds` đều dùng chung list đó.
- Lần gọi trước thêm gì vào thì lần sau vẫn còn.
- Dùng `None` làm mặc định rồi tạo list mới ở trong hàm.
:::

:::hoi kt-1
In ra gì?
```
def f(a, b=10, *args):
    return a + b + len(args)
print(f(1, 2, 3, 4))
```
- [ ] 10 :: Đó là tổng cả bốn số. `len(args)` chỉ đếm số phần tử còn thừa.
- [x] 5 :: a = 1, b = 2, còn 3 và 4 vào `args`. Kết quả là 1 + 2 + 2.
- [ ] 13 :: Đã truyền 2 cho `b` nên giá trị mặc định 10 không được dùng.
:::
