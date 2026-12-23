---
title: Kế thừa, đa hình và dataclass
phase: 1
order: 16
summary: Python đi tìm method ở đâu, super() gọi ai, và khi nào thì đừng kế thừa.
pattern: đa hình, interface chung
needs: [class-object]
mainTask: hinh-hoc
videos:
  - id: rq8cL2XMM5M
    title: "Python OOP Tutorial 3: classmethods and staticmethods"
    range: Dài 15:20, xem cả video
    why: Bổ sung hai loại method bài này không nói kỹ.
    ask: Tham số cls là gì?
  - id: x3v9zMX1s4s
    title: "Python Tutorial: Duck Typing and Asking Forgiveness, Not Permission (EAFP)"
    range: Dài 15:23, xem cả video
    why: Cách nghĩ rất riêng của Python, khác hẳn C++.
    ask: Vì sao Python không cần khai báo interface?
pcc: Chương 9, phần inheritance | Ví dụ xe điện kế thừa xe thường.
sources:
  - title: Classes, mục Inheritance
    url: https://docs.python.org/3/tutorial/classes.html
    note: Thứ tự tìm thuộc tính qua các class cha, super()
    checked: "2026-12-22"
  - title: Tài liệu module dataclasses
    url: https://docs.python.org/3/library/dataclasses.html
    note: Những method được sinh sẵn, và vì sao giá trị mặc định là list thì báo lỗi
    checked: "2026-12-22"
---

# 1. Ai trả lời
> Class con có method trùng tên với class cha.

:::hoi doan-1
In ra gì?
```
class ConVat:
    def keu(self):
        return "..."
    def noi(self):
        return self.keu()

class Meo(ConVat):
    def keu(self):
        return "meo"

print(Meo().noi())
```
- [ ] ... :: `noi` được viết ở class cha, nhưng `self` lại là một con mèo.
- [x] meo :: `self.keu()` tìm bắt đầu từ class của `self`, tức là `Meo`. Trong C++, bạn phải viết `virtual` mới được như vậy. Python thì luôn thế.
- [ ] Báo lỗi :: `Meo` không có `noi` nên lấy của `ConVat`. Hoàn toàn bình thường.
:::

:::hoi nhac-1
Nhắc bài class. In ra gì?
```
class A:
    def __init__(self):
        self.n = 0
    def tang(self):
        self.n += 1
        return self
print(A().tang().tang().n)
```
- [ ] 1 :: `tang` trả về chính object đó, nên lần gọi thứ hai cộng tiếp.
- [x] 2 :: Trả về `self` cho phép gọi nối nhau. Bạn sẽ thấy kiểu này nhiều trong Pandas và PyTorch.
- [ ] Báo lỗi :: Sẽ lỗi nếu quên `return self`, vì khi đó `tang()` trả về None.
:::

# 2. Hỏi mẹ, hỏi bà
> Không biết thì hỏi lên trên.

Bạn được hỏi một công thức nấu ăn. Bạn biết thì trả lời luôn. Không biết thì hỏi mẹ. Mẹ không biết thì hỏi bà.

`class Meo(ConVat)` nghĩa là: cái gì `Meo` không có thì lấy của `ConVat`. Class con chỉ cần viết phần **khác**.

`super()` là "hỏi mẹ" một cách rõ ràng: "chạy cách làm của class cha, rồi tôi làm thêm phần của tôi".

# 3. Vì sao cần, và khi nào thì đừng
> Giá trị thật không nằm ở chỗ đỡ gõ code.

Giá trị thật là **đa hình**: viết một vòng lặp gọi `h.dien_tich()` cho mọi hình, không cần biết nó là hình gì. Thêm loại hình mới thì vòng lặp không phải sửa.

Python còn đi xa hơn: không cần chung class cha. Object nào có `dien_tich()` thì dùng được. Người ta gọi đó là duck typing.

Hỏi hai câu trước khi kế thừa:

- "Mèo **là một** con vật" đúng thì kế thừa được.
- "Xe **có một** động cơ" thì đừng kế thừa. Cho xe giữ một object động cơ ở bên trong. Cách này gọi là composition, và thường nên chọn trước.

## Kế thừa từng dòng

:::chay con_vat.py
class ConVat:  #: **Class cha** (*base class*): phần chung của mọi con vật.
    def __init__(self, ten):
        self.ten = ten
    def keu(self):
        return "..."  #: Cách làm mặc định. Class con có thể thay.
    def gioi_thieu(self):
        return f"{self.ten} kêu {self.keu()}"  #: Gọi `self.keu()`. `self` là object **thật**, nên nếu nó là mèo thì chạy cách kêu của mèo, dù dòng này viết ở class cha.
class Meo(ConVat):  #: Trong ngoặc là class cha. `Meo` có sẵn mọi thứ của `ConVat`.
    def keu(self):  #: Viết lại method cùng tên, gọi là **ghi đè** (*override*).
        return "meo"
class MeoNha(Meo):
    def __init__(self, ten, chu):
        super().__init__(ten)  #: Nhờ class cha làm phần của nó: gắn `self.ten`. Quên dòng này thì object không có `ten`, và lỗi chỉ hiện ra về sau.
        self.chu = chu  #: Rồi mới làm phần riêng của mình.
for v in [ConVat("Con gì đó"), Meo("Mun"), MeoNha("Miu", "Lan")]:
    print(v.gioi_thieu())  #: Cùng một dòng code, ba kết quả. Đó là **đa hình** (*polymorphism*).
print(isinstance(MeoNha("A", "B"), ConVat))  #: Mèo nhà cũng là một con vật, nên `True`.
:::

**Thứ tự đi tìm:** khi viết `v.keu()`, Python tìm trong object, rồi class của nó, rồi class cha, rồi cha của cha, dừng ở chỗ đầu tiên thấy. Xem thứ tự đó bằng `MeoNha.__mro__`.

**`@dataclass`** dành cho class chủ yếu để chở dữ liệu. Ba dòng này:

```
@dataclass
class Diem:
    x: float
    y: float
```

thay cho việc tự viết `__init__`, `__repr__` để in ra đẹp, và `__eq__` để so sánh. Nó đọc danh sách tên và kiểu rồi viết hộ bạn.

# 4. Đi tìm method
> Xem khung hàm nào mở ra khi gọi super().

:::lab
## super()
class Nguoi:
    def __init__(self, ten):
        self.ten = ten

class SinhVien(Nguoi):
    def __init__(self, ten, lop):
        super().__init__(ten)
        self.lop = lop

a = SinhVien("An", "AI2")
print(a.ten, a.lop)
? 11 | An | None AI2
## Đa hình
class Vuong:
    def __init__(self, a):
        self.a = a
    def dt(self):
        return self.a ** 2

class ChuNhat:
    def __init__(self, a, b):
        self.a, self.b = a, b
    def dt(self):
        return self.a * self.b

tong = 0
for h in [Vuong(3), ChuNhat(2, 5)]:
    tong += h.dt()
print(tong)
? 16 | 9 | 10
## dataclass
from dataclasses import dataclass, field

@dataclass
class Mau:
    cau: str
    nhan: list = field(default_factory=list)

a = Mau("hay quá")
b = Mau("hay quá")
a.nhan.append("khen")
print(a == b)
? 11 | True | Báo lỗi
:::

**dataclass** viết giúp bạn `__init__`, `__repr__` và `__eq__` từ danh sách thuộc tính. Dùng khi class chủ yếu để chở dữ liệu.

Giá trị mặc định là list thì phải viết `field(default_factory=list)`. Viết `nhan: list = []` thì Python báo lỗi ngay, để cứu bạn khỏi cái bẫy dùng chung đã gặp ở hai bài trước.

# 5. Tự code: các loại hình
> Class cha viết phần chung, class con viết phần khác.

:::code hinh-hoc
:::

# 6. Trong AI: mọi lớp mạng đều có forward
> Đa hình là lý do ghép được mạng neural như ghép LEGO.

:::chay ghep_lop.py
class Lop:  #: Class cha chỉ đặt ra **luật**: ai muốn là một lớp mạng thì phải có `forward`.
    def forward(self, x):
        raise NotImplementedError("class con phải viết forward")  #: Quên viết `forward` ở class con thì gọi tới là báo lỗi rõ ràng, thay vì im lặng trả về `None`.

class NhanCong(Lop):  #: Lớp tuyến tính: nhân rồi cộng.
    def __init__(self, w, b):
        self.w, self.b = w, b  #: Gán hai thuộc tính trên một dòng.
    def forward(self, x):
        return [self.w * v + self.b for v in x]  #: Áp lên từng số trong list.

class ReLU(Lop):  #: Lớp này không có gì để nhớ nên không cần `__init__`.
    def forward(self, x):
        return [max(0, v) for v in x]

mang = [NhanCong(2, -3), ReLU(), NhanCong(10, 1)]  #: Một mạng neural chỉ là **list các lớp**, xếp theo thứ tự.
x = [1, 2, 3]
for lop in mang:  #: Đầu ra của lớp trước là đầu vào của lớp sau.
    x = lop.forward(x)  #: Cùng một lời gọi, mỗi loại lớp làm một kiểu. Vòng lặp không có một câu `if` nào.
    print(f"{type(lop).__name__:9} {x}")  #: `type(lop).__name__` là tên class. `:9` chừa 9 cột cho thẳng hàng.
:::

Vòng lặp không biết và không cần biết từng lớp làm gì. Thêm một loại lớp mới thì chỉ viết thêm class.

# 7. Lỗi hay gặp
> Quên super().__init__() là lỗi số một.

:::hoi loi-1
In ra gì?
```
class A:
    def __init__(self):
        self.x = 1
class B(A):
    def __init__(self):
        self.y = 2
print(B().x)
```
- [ ] 1 :: `B` có `__init__` riêng nên `__init__` của `A` không chạy.
- [x] Báo AttributeError :: Không ai tạo `x` cả. Phải gọi `super().__init__()` trong `B`. PyTorch cũng báo lỗi nếu bạn quên dòng này trong model.
- [ ] None :: Thuộc tính chưa được tạo thì báo lỗi, không ra None.
:::

:::hoi loi-2
In ra gì?
```
from dataclasses import dataclass
@dataclass
class A:
    ds: list = []
print(A().ds)
```
- [ ] [] :: Python chặn ngay lúc định nghĩa class, chưa kịp tạo object.
- [x] Báo ValueError :: Thông báo nhắc bạn dùng `default_factory`. Đây là một trong những lỗi tốt nhất của Python: nó ngăn bug trước khi xảy ra.
- [ ] None :: Class không tạo được thì không có object nào.
:::

:::hoi loi-3 tay
Bạn cần class `GioHang` chứa nhiều sản phẩm. Cách nào tốt hơn?
- [ ] `class GioHang(list)` :: Khi đó ai cũng gọi được `sort()`, `insert()`, `gio * 2`... những thứ vô nghĩa với giỏ hàng, và luật của bạn bị vượt qua.
- [x] `GioHang` có thuộc tính `self.mon = []` bên trong :: Giỏ hàng **có** một danh sách, không phải **là** một danh sách. Bạn chọn đúng những method muốn cho dùng.
- [ ] Không khác gì nhau :: Khác nhiều khi phải giữ luật, ví dụ số lượng không được âm.
:::

# 8. Bài tập
> Bài khó là một bản nhỏ của nn.Sequential.

:::baitap nhan-vien don-hang sequential
:::

# 9. Kiểm tra
> Cho ví dụ của riêng bạn.

:::giaithich giai-thich
Đa hình giúp gì khi sau này phải thêm một loại hình mới?
- Code gọi `h.dien_tich()` mà không cần biết h là loại gì.
- Mỗi loại tự biết cách tính của mình.
- Thêm loại mới chỉ cần viết class mới có method cùng tên.
- Không phải sửa vòng lặp hay thêm một chuỗi if theo loại.
:::

:::hoi kt-1
In ra gì?
```
class A:
    def f(self): return "A"
class B(A):
    def f(self): return "B" + super().f()
class C(B):
    pass
print(C().f())
```
- [ ] A :: `C` không có `f` nên lấy của `B` trước, chưa tới `A`.
- [x] BA :: Tìm thấy `f` ở `B`. `super().f()` trong `B` gọi tiếp của `A`.
- [ ] B :: `B.f` có gọi thêm `super().f()`.
:::
