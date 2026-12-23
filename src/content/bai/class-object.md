---
title: Class và object
phase: 1
order: 14
summary: self là gì, thuộc tính nằm ở đâu, và vì sao a + b chạy được với kiểu do bạn tự viết.
pattern: đóng gói trạng thái
needs: [ham-scope, dict-set]
mainTask: tai-khoan
videos:
  - id: ZDa-Z5JzLYM
    title: "Python OOP Tutorial 1: Classes and Instances"
    range: Dài 15:24, xem cả video
    why: Giải thích self bằng cách gọi hàm theo hai kiểu.
    ask: emp_1.fullname() và Employee.fullname(emp_1) khác nhau gì không?
  - id: BJ-VvGyQxho
    title: "Python OOP Tutorial 2: Class Variables"
    range: Dài 11:41, xem cả video
    why: Đúng lỗi đầu tiên ở bước 7.
    ask: Khi nào nên dùng biến của class?
pcc: Chương 9, classes | Chương hay nhất của sách với người mới.
sources:
  - title: Classes
    url: https://docs.python.org/3/tutorial/classes.html
    note: Biến của class dùng chung cho mọi object, biến của object thì riêng
    checked: "2026-12-22"
---

# 1. Hai con chó
> Sửa con này, con kia có đổi không?

:::hoi doan-1
In ra gì?
```
class Cho:
    def __init__(self, ten):
        self.ten = ten

a = Cho("Mực")
b = Cho("Vàng")
a.ten = "Đen"
print(b.ten)
```
- [ ] Đen :: `a` và `b` là hai object riêng, mỗi con có `ten` của mình.
- [x] Vàng :: Mỗi lần gọi `Cho(...)` tạo một object mới với thuộc tính riêng.
- [ ] Mực :: "Mực" là tên cũ của `a`, không liên quan tới `b`.
:::

:::hoi nhac-1
Nhắc bài hàm. In ra gì?
```
def f(a, *b, c=0):
    return len(b) + c
print(f(1, 2, 3, c=5))
```
- [x] 7 :: `a` nhận 1, `b` nhận (2, 3) nên dài 2, cộng c là 5.
- [ ] 8 :: Số 1 đã vào `a`, không nằm trong `b`.
- [ ] 5 :: `b` không rỗng, nó có 2 và 3.
:::

# 2. Bản thiết kế và căn nhà
> Class là bản vẽ. Object là căn nhà xây từ bản vẽ đó.

Một bản vẽ xây được nhiều nhà. Sơn nhà này màu xanh thì nhà kia không đổi màu. Nhưng cả hai có cùng kiểu cửa vì chung bản vẽ.

- **Class**: mô tả object có gì và làm được gì.
- **Object** (instance): một cái cụ thể, tạo bằng `Cho("Mực")`.
- **Thuộc tính**: dữ liệu của object, như `a.ten`.
- **Method**: hàm viết trong class, như `a.sua()`.

`self` là "chính object này", giống `this` của C++. Khác ở chỗ Python bắt bạn viết nó ra làm tham số đầu tiên. `a.sua()` thật ra là `Cho.sua(a)`.

# 3. Vì sao gom dữ liệu với hàm
> Khi nào thì dict là đủ, khi nào cần class?

Bạn có thể giữ tài khoản trong dict: `{"chu": "An", "du": 100}`. Nhưng khi đó bất kỳ dòng code nào cũng viết được `tk["du"] = -500`, và không ai chặn.

Với class, việc rút tiền đi qua method `rut`, và luật "không được âm" nằm ở **một chỗ**. Đó là lý do chính: giữ dữ liệu cùng với luật của nó.

- Chỉ cần chở dữ liệu đi: dict, tuple hoặc dataclass (bài sau).
- Dữ liệu có luật phải giữ, có trạng thái thay đổi theo thời gian: class.
- Chỉ có một hàm và không nhớ gì: viết hàm, đừng viết class.

## Viết một class, đọc từng dòng

:::chay class_dau_tien.py
class Cho:  #: Tạo bản vẽ tên `Cho`. Tên class viết hoa chữ đầu mỗi từ, để phân biệt với hàm.
    def __init__(self, ten, tuoi):  #: Hàm này **tự chạy** mỗi khi tạo một object mới. `self` là chính object đang được tạo, Python tự đưa vào.
        self.ten = ten  #: Gắn dữ liệu lên object. Vế phải là tham số vừa nhận, vế trái là chỗ cất **lâu dài**. Quên `self.` thì giá trị mất ngay khi hàm xong.
        self.tuoi = tuoi
    def sua(self):  #: Method: hàm thuộc về class. Tham số đầu luôn là `self`.
        return f"{self.ten}: gâu gâu"  #: Phải viết `self.ten`, không phải `ten`. Python không tự hiểu là bạn đang nói về object nào.
    def them_tuoi(self):
        self.tuoi += 1  #: Method sửa được dữ liệu của object.
a = Cho("Mực", 3)  #: Gọi tên class như gọi hàm. Python tạo object trống, rồi gọi `__init__(object_đó, "Mực", 3)`.
b = Cho("Vàng", 5)  #: Object thứ hai, dữ liệu riêng.
print(a.sua(), "|", b.sua())  #: `a.sua()` thật ra là `Cho.sua(a)`. Đó là lý do method cần `self`.
a.them_tuoi()
print(a.tuoi, b.tuoi)  #: Chỉ `a` đổi.
:::

Để ý: lúc gọi bạn đưa **hai** đối số, nhưng `__init__` có **ba** tham số. `self` được Python điền hộ. Quên viết `self` trong định nghĩa sẽ gặp lỗi nghe rất khó hiểu: *takes 0 positional arguments but 1 was given*.

**Dấu gạch dưới trước tên**, như `_so_du`, là lời nhắn "đồ trong nhà, người ngoài đừng đụng". Python không cấm, chỉ là thói quen chung. C++ thì cấm thật bằng `private`.

# 4. Bên trong object
> Object chỉ giữ thuộc tính. Method nằm ở class và dùng chung.

:::lab
## Tạo và gọi
class Dem:
    def __init__(self, dau):
        self.so = dau

    def tang(self):
        self.so += 1
        return self.so

a = Dem(5)
b = a
b.tang()
print(a.so)
? 12 | 5 | 1
## Dùng chung ở class
class Tui:
    do = []

    def bo(self, x):
        self.do.append(x)

a = Tui()
b = Tui()
a.bo("bút")
print(b.do)
? 10 | [] | Báo lỗi
## Dấu cộng của bạn
class Tien:
    def __init__(self, so):
        self.so = so

    def __add__(self, khac):
        return Tien(self.so + khac.so)

    def __repr__(self):
        return f"{self.so}đ"

print(Tien(5) + Tien(7))
? 11 | 12 | 5đ7đ
:::

Khi viết `a.ten`, Python tìm trong object trước, không thấy thì tìm trong class. Vì vậy `do = []` viết ở thân class là **một list cho mọi object**.

Các method có hai gạch dưới hai bên để Python gọi giúp bạn: `a + b` gọi `__add__`, `print(a)` gọi `__str__` hoặc `__repr__`, `len(a)` gọi `__len__`, `a == b` gọi `__eq__`.

# 5. Tự code: tài khoản ngân hàng
> Luật của dữ liệu nằm trong class, không nằm ở người gọi.

:::code tai-khoan
:::

# 6. Trong AI: một neuron là một object
> Nó giữ trọng số, và biết tính kết quả.

:::chay neuron.py
class Neuron:  #: Một neuron: nhận vài số, nhân mỗi số với một trọng số, cộng lại.
    def __init__(self, trong_so, lech):  #: Mỗi neuron có bộ trọng số riêng và một độ lệch (*bias*) riêng.
        self.w = trong_so  #: Cất vào object để các method khác dùng lại.
        self.b = lech

    def __call__(self, x):  #: Method đặc biệt: có nó thì gọi được object như gọi hàm, `n([2, 1])`.
        tong = sum(w * v for w, v in zip(self.w, x)) + self.b  #: `zip` ghép từng trọng số với đầu vào tương ứng. Nhân từng cặp, cộng hết, rồi cộng độ lệch.
        return max(0, tong)  #: Hàm ReLU: âm thì thành 0.

    def __repr__(self):  #: Quyết định `print(n)` hiện ra gì. Không viết thì chỉ thấy `<Neuron object at 0x7f...>`.
        return f"Neuron({len(self.w)} đầu vào)"

n = Neuron([0.5, -1.0], lech=0.2)  #: Hai trọng số 0.5 và -1.0. `lech=0.2` ghi rõ tên cho dễ đọc.
print(n)
print(n([2, 1]))  #: 0.5×2 + (-1.0)×1 + 0.2 = 0.2.
print(n([4, 1]))  #: 0.5×4 - 1 + 0.2 = 1.2. Cùng một object, đầu vào khác.
:::

PyTorch viết đúng kiểu này: `model = nn.Linear(2, 1)` tạo object giữ trọng số, rồi `model(x)` gọi nó như một hàm.

# 7. Lỗi hay gặp
> Hai lỗi đầu chạy được nhưng sai, lỗi cuối thì báo ngay.

:::hoi loi-1
In ra gì?
```
class Lop:
    sv = []
    def them(self, ten):
        self.sv.append(ten)
a, b = Lop(), Lop()
a.them("An")
b.them("Bình")
print(a.sv)
```
- [ ] ['An'] :: `sv` nằm ở class nên cả hai lớp dùng chung một list.
- [x] ['An', 'Bình'] :: Phải tạo list trong `__init__`: `self.sv = []`. Đây là anh em với cái bẫy tham số mặc định.
- [ ] Báo lỗi :: `self.sv` không có trong object nên Python lấy ở class. Không có lỗi nào.
:::

:::hoi loi-2
In ra gì?
```
class Diem:
    def __init__(self, x):
        self.x = x
print(Diem(1) == Diem(1))
```
- [ ] True :: Python không tự biết so theo `x`. Mặc định nó hỏi có phải cùng một object không.
- [x] False :: Muốn so theo giá trị thì viết `__eq__`, hoặc dùng dataclass để có sẵn.
- [ ] Báo lỗi :: Mọi object đều so được bằng `==`.
:::

:::hoi loi-3
In ra gì?
```
class A:
    def chao():
        print("chào")
A().chao()
```
- [ ] chào :: Thiếu `self` nên hàm không nhận được object.
- [x] Báo TypeError :: Thông báo là "takes 0 positional arguments but 1 was given". Cái "1 được đưa vào" chính là object. Thấy câu này thì kiểm tra `self`.
- [ ] None :: Lời gọi hỏng trước khi hàm kịp chạy.
:::

# 8. Bài tập
> Bài khó tự viết phép toán cho vector.

:::baitap nhiet-do ngan-xep vector
:::

# 9. Kiểm tra
> Đừng dùng từ "bản thiết kế" nếu bạn không chắc nó nghĩa là gì.

:::giaithich giai-thich
`self` là gì? Vì sao gọi `a.tang()` không truyền gì mà hàm `tang(self)` vẫn nhận được một tham số?
- `self` là object đang được gọi, giống `this` trong C++.
- `a.tang()` được Python đổi thành `Dem.tang(a)`.
- Nhờ đó một hàm viết một lần ở class dùng được cho mọi object.
- Thuộc tính gắn vào `self` là riêng của object đó.
:::

:::hoi kt-1
In ra gì?
```
class A:
    x = 1
a = A()
a.x = 5
print(A.x, a.x)
```
- [ ] 5 5 :: Gán `a.x` tạo thuộc tính ngay trên object `a`, không sửa class.
- [x] 1 5 :: Đọc thì tìm từ object rồi tới class. Gán thì luôn ghi vào object.
- [ ] 1 1 :: Object `a` giờ có `x` riêng là 5, che mất `x` của class.
:::
