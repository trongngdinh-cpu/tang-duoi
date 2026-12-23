---
title: Autograd, tự viết một PyTorch tí hon
phase: 6
order: 4
summary: Để máy tự đi ngược. Mỗi phép tính tự nhớ cách chia gradient, và mọi mạng neural chỉ còn là viết lượt xuôi.
pattern: ghi lại đồ thị lúc xuôi, đi ngược theo thứ tự topo
needs: [backprop-mlp, topo-sort, class-object]
mainTask: autograd
lab:
  id: autograd
  title: Đồ thị tự mọc lên khi tính
  text: Mỗi phép toán thêm một nút, rồi backward đi ngược từ nút cuối.
videos:
  - "VMj-3S1tku0 | The spelled-out intro to neural networks and backpropagation, building micrograd | Andrej Karpathy | Xem sau khi nộp bài 5, ít nhất tới đoạn viết backward | Người nói xây lại đúng thứ bạn vừa viết, giải thích từng dòng. | Vì sao phải += khi cộng gradient?"
sources:
  - "micrograd | https://github.com/karpathy/micrograd | Mã nguồn gốc, khoảng 100 dòng"
  - "PyTorch, Autograd mechanics | https://docs.pytorch.org/docs/stable/notes/autograd.html | PyTorch ghi đồ thị và đi ngược thế nào"
---

# 1. Viết lại backprop lần thứ mười
> Mỗi lần đổi kiến trúc mạng, bạn phải viết lại toàn bộ lượt ngược.

:::hoi doan-1 tay
Thêm một lớp ở giữa mạng. Phần nào của code backprop ở bài trước phải sửa?
- [ ] Không phải sửa gì, công thức backprop tự nhận ra lớp mới khi chạy :: Lượt ngược của lớp mới chưa có ai viết.
- [x] Phải thêm các dòng ngược cho lớp mới, đúng chỗ, đúng thứ tự :: Rất dễ sai. Máy có thể tự làm việc này nếu mỗi phép tính **tự nhớ** cách đi ngược của nó.
- [ ] Phải viết lại từ đầu :: Không tới mức đó, nhưng cũng khá mệt.
:::

:::hoi nhac-1 tay
Nhắc bài Chain rule. Một biến ảnh hưởng tới loss qua hai đường. Gradient của nó là gì?
- [x] Tổng của hai đường :: Nên trong code luôn là `+=`. Hôm nay sẽ viết đúng dòng đó.
- [ ] Đường lớn hơn :: Mọi đường đều góp phần.
- [ ] Tích của hai đường :: Nhân dọc theo một đường, cộng giữa các đường.
:::

# 2. Hóa đơn có ghi nguồn gốc
> Mỗi con số tự biết nó từ đâu ra.

Bình thường `c = a * b` chỉ cho ra một con số, quên luôn a và b. Thử tưởng tượng c mang theo mảnh giấy: "tôi là tích của a và b, ai phàn nàn tôi thì chia cho a phần b, chia cho b phần a".

Cứ tính bình thường, các mảnh giấy tự nối thành một đồ thị. Muốn đi ngược thì đọc các mảnh giấy từ cuối về đầu.

# 3. Ba mảnh ghép
> Class, operator overloading, topological sort. Bạn đã học cả ba.

## Xem nó chạy trước khi tự viết

Ở bài trước, mỗi lần đổi mạng là phải ngồi suy ra lại bốn dòng đi ngược. **Autograd** (*automatic differentiation*) làm việc đó thay bạn: bạn chỉ viết lượt xuôi, máy tự ghi lại từng phép tính rồi đi ngược.

**Đồ thị tính toán** (*computational graph*) là hình vẽ của bản ghi đó: mỗi con số là một nút, mỗi phép tính nối các nút cha với nút con. Với $L = (a \cdot b + c) \cdot a$:

| Nút | Tính từ | Giá trị khi $a = 2, b = 3, c = 1$ |
|---|---|---|
| $d$ | $a \cdot b$ | 6 |
| $e$ | $d + c$ | 7 |
| $L$ | $e \cdot a$ | 14 |

Đi ngược: $g_L = 1$. Phép nhân cuối chia cho $e$ phần $a = 2$, chia cho $a$ phần $e = 7$. Phép cộng chuyển nguyên 2 cho $d$ và $c$. Phép nhân đầu chia cho $a$ phần $2 \times 3 = 6$, cho $b$ phần $2 \times 2 = 4$.

Biến $a$ nhận từ **hai** đường: $7 + 6 = 13$. Vì vậy trong code phải là `+=`, không phải `=`. Quên dấu cộng là lỗi hay gặp nhất khi tự viết autograd.

## Hai mẹo Python sẽ cần

:::chay operator_va_closure.py
class So:
    def __init__(self, v):
        self.v = v
    def __add__(self, khac):  #: Python gọi hàm này khi gặp dấu `+`. Đó là *operator overloading*.
        return So(self.v + khac.v)
print((So(2) + So(3)).v)
def tao_ham(k):
    def nhan(x):  #: Hàm bên trong nhớ được `k` của hàm bên ngoài, kể cả khi hàm ngoài đã chạy xong. Đó là *closure*.
        return k * x
    return nhan
gap_ba = tao_ham(3)
print(gap_ba(10))  #: Trong autograd, mỗi nút sẽ giữ một hàm như vậy, nhớ sẵn cha của nó là ai.
:::


1. Class `So` giữ `v` (giá trị), `g` (gradient, bắt đầu bằng 0), các số cha, và một hàm `_nguoc`.
2. Mỗi phép toán tạo ra một `So` mới và gắn cho nó hàm `_nguoc` riêng:

$$
c = a + b: \; g_a \mathrel{+}= g_c, \; g_b \mathrel{+}= g_c \qquad c = a \cdot b: \; g_a \mathrel{+}= b \, g_c, \; g_b \mathrel{+}= a \, g_c
$$

3. `backward()`: xếp mọi nút theo thứ tự topo, đặt `g = 1` cho nút cuối, rồi gọi `_nguoc` từ cuối về đầu.

Vì sao cần thứ tự topo? Một nút chỉ được chia gradient cho cha **sau khi** đã nhận đủ từ mọi nút con.

PyTorch làm y như vậy, khác ở chỗ mỗi nút là cả một tensor và phép tính viết bằng C++. Đồ thị được dựng lại **mỗi lần chạy**, nên `if` và `for` của Python dùng thoải mái trong mô hình.

:::hoi vi-sao tay
Vì sao `loss.item()` hoặc `with torch.no_grad()` quan trọng khi chỉ muốn theo dõi loss?
- [ ] Để in ra cho đẹp :: Đó chỉ là chuyện phụ.
- [x] Giữ biến loss là giữ cả đồ thị phía sau nó, bộ nhớ phình dần :: Lỗi kinh điển: `tong += loss` trong vòng lặp train làm tràn GPU sau vài nghìn bước.
- [ ] Để con số loss in ra chính xác hơn, không bị lẫn với giá trị của các bước trước :: Giá trị không đổi.
:::

# 4. Xem đồ thị mọc lên
> L = (a·b + c)·a. Để ý biến a được dùng hai lần.

:::thuat khoa=autograd
## Tự đi ngược
goi: tinh(a, b, c)
nhap: a = 2 :: a
nhap: b = -3 :: b
nhap: c = 10 :: c
mau: Số khác | a=3 | b=1 | c=-5
kiem: all(abs(v) <= 20 for v in (a, b, c)) :: Các số từ -20 tới 20.
ve: dt canh | dang=nay | da=xong | nhan=nhan | vt={"a": (0, 0), "b": (0, 1.3), "a·b": (1.2, 0.7), "c": (1.2, 2), "+c": (2.4, 1.3), "L": (3.5, 0.5)} | ten=Dưới mỗi nút: giá trị, ∂ là gradient
ve: day thu_tu | ten=Thứ tự topo
---
#%%
class So:
    def __init__(self, ten, v, cha=(), nguoc=None):
        self.ten, self.v, self.g, self.cha, self.nguoc = ten, v, 0, cha, nguoc
def tinh(a, b, c):
    nut, canh, xong, nhan, nay, thu_tu = {}, {}, [], {}, None, []
    def them(s):
        nut[s.ten] = s
        canh.setdefault(s.ten, [])
        for p in s.cha:
            canh[p.ten] = canh[p.ten] + [s.ten]
        nhan[s.ten] = f"{s.v:g}"
        return s
    A, B, C = them(So("a", a)), them(So("b", b)), them(So("c", c))  #= Ba số ban đầu, chưa có cha  #: Ba nút lá: a = {a}, b = {b}, c = {c}.
    nay = "a·b"
    m = them(So("a·b", a * b, (A, B), "nhân"))  #= Mỗi phép tính tạo một nút mới, nhớ cha và cách đi ngược  #: Phép nhân tạo nút a·b = {a * b}, nhớ cha là a và b.
    nay = "+c"
    s = them(So("+c", m.v + c, (m, C), "cộng"))  #: Phép cộng tạo nút {m.v + c}, cha là a·b và c.
    nay = "L"
    L = them(So("L", s.v * a, (s, A), "nhân"))  #: Phép nhân cuối: L = {s.v * a}. Biến a lại làm cha một lần nữa.
    thu_tu = ["a", "b", "a·b", "c", "+c", "L"]  #= Xếp theo thứ tự topo  #: Cha luôn đứng trước con. Sẽ đi ngược từ phải sang trái.
    L.g = 1
    for ten in reversed(thu_tu):  #= Đi ngược: mỗi nút chia gradient cho cha
        n, nay = nut[ten], ten
        if n.cha:
            p, q = n.cha
            p.g += n.g * q.v if n.nguoc == "nhân" else n.g
            q.g += n.g * p.v if n.nguoc == "nhân" else n.g  #= Nhân thì đổi chéo, cộng thì chia nguyên, luôn cộng dồn  #: Nút {ten} ({n.nguoc}, gradient {n.g}) chia cho {p.ten}: thành {p.g}, cho {q.ten}: thành {q.g}.
        xong.append(ten)
        for k in nut.values():
            nhan[k.ten] = f"{k.v:g} ∂{k.g:g}"
    return A.g, B.g, C.g  #: Xong. dL/da = {A.g}, gồm hai phần cộng lại vì a được dùng hai lần.
:::

# 5. Tự code: autograd
> Viết xong bài này là bạn hiểu PyTorch hơn phần lớn người dùng nó.

:::code autograd
:::

# 6. Trong AI: train mạng mà không viết dòng ngược nào
> Bản tí hon trên mảng NumPy, đủ để thấy cả ý tưởng.

:::chay tensor_ti_hon.py
import numpy as np
class T:  #: Một mảng NumPy biết tự nhớ nguồn gốc.
    def __init__(self, v, cha=(), nguoc=lambda g: ()):  #: `cha` là các mảng tạo ra nó. `nguoc` nhận gradient của nó, trả về phần của từng cha.
        self.v = np.asarray(v, float)
        self.g = 0
        self.cha, self.nguoc = cha, nguoc
    def __matmul__(a, b):  #: Dấu `@`. Cha trái nhận g·Bᵀ, cha phải nhận Aᵀ·g.
        return T(a.v @ b.v, (a, b), lambda g: (g @ b.v.T, a.v.T @ g))
    def __add__(a, b):
        def nguoc(g):  #: Độ lệch được broadcasting cho mọi hàng lúc xuôi, nên lúc ngược phải cộng dồn các hàng.
            return g, (g.sum(0) if b.v.ndim < a.v.ndim else g)
        return T(a.v + b.v, (a, b), nguoc)
    def relu(a):  #: ReLU: chỗ nào đang đóng thì gradient bị chặn lại.
        return T(a.v * (a.v > 0), (a,), lambda g: (g * (a.v > 0),))
    def mse(a, y):  #: Loss: nút cuối của đồ thị, ra đúng một con số.
        return T(((a.v - y) ** 2).mean(), (a,), lambda g: (g * 2 * (a.v - y) / y.size,))
    def backward(self):
        thu_tu, xem = [], set()
        def di(n):  #: DFS: đi hết các cha rồi mới ghi tên mình. Ra thứ tự topo.
            if id(n) not in xem:
                xem.add(id(n))
                for c in n.cha:
                    di(c)
                thu_tu.append(n)
        di(self)
        self.g = np.ones_like(self.v)  #: Loss đổi 1 thì chính nó đổi 1.
        for n in reversed(thu_tu):  #: Từ cuối về đầu, chia gradient cho các cha.
            for c, d in zip(n.cha, n.nguoc(n.g)):
                c.g = c.g + d  #: Cộng dồn, vì một nút có thể có nhiều con.
r = np.random.default_rng(0)
X = r.uniform(-1, 1, (200, 2))
y = X[:, :1] * X[:, 1:] * 4  #: Việc cần học: nhân hai số với nhau.
W1, b1 = T(r.normal(size=(2, 32))), T(np.zeros(32))
W2, b2 = T(r.normal(size=(32, 1)) * 0.2), T(np.zeros(1))
tham_so = (W1, b1, W2, b2)
for buoc in range(501):
    L = ((T(X) @ W1 + b1).relu() @ W2 + b2).mse(y)  #: Chỉ viết lượt xuôi. Đồ thị tự mọc lên.
    for p in tham_so:
        p.g = 0  #: Xóa gradient của bước trước, trong PyTorch là `zero_grad`.
    L.backward()  #: Đi ngược.
    for p in tham_so:
        p.v -= 0.1 * p.g  #: Chỉnh trọng số, trong PyTorch là `step`.
    if buoc % 125 == 0:
        print(f"bước {buoc:3}: loss {float(L.v):.4f}")
:::

Ba dòng cuối của vòng lặp là `zero_grad`, `backward`, `step`. Bài sau gặp lại nguyên xi trong PyTorch.

# 7. Lỗi hay gặp
> Dấu bằng thay cho dấu cộng bằng.

:::hoi loi-1
Đi ngược theo thứ tự sai: nút chia cho cha trước khi nhận đủ. In ra gì?
```
# y = m + m, m = 2x, x = 1. Gradient đúng của x là 4.
g_m = 1            # mới nhận từ đường thứ nhất
g_x = 2 * g_m      # chia cho cha quá sớm
g_m += 1           # đường thứ hai tới sau
print(g_x)
```
- [x] 2 :: Thiếu một nửa. Thứ tự topo đảm bảo m đã nhận đủ 2 trước khi chia tiếp.
- [ ] 4 :: Đúng ra phải vậy, nhưng đã chia quá sớm.
- [ ] 1 :: Còn nhân với 2.
:::

:::hoi loi-2 tay
Trong PyTorch, sửa tại chỗ `x += 1` rồi `backward()` báo lỗi "modified by an inplace operation". Vì sao?
- [ ] PyTorch không hỗ trợ phép cộng tại chỗ cho tensor có gradient :: Có hỗ trợ.
- [x] Lượt ngược cần giá trị cũ của x mà giờ nó đã bị ghi đè :: Ví dụ phép nhân phải nhớ hai số ban đầu. PyTorch đếm phiên bản của mỗi tensor để bắt lỗi này thay vì âm thầm tính sai.
- [ ] Hết bộ nhớ :: Lỗi hết bộ nhớ có thông báo khác.
:::

# 8. Bài tập
> Bài cuối là một mạng neural hoàn chỉnh, chạy trên autograd của bạn.

:::baitap them-phep-tinh ve-lai-shape mang-tren-autograd
:::

# 9. Kiểm tra
> Nhớ hóa đơn ghi nguồn gốc.

:::giaithich giai-thich
Khi gọi `loss.backward()`, bên trong diễn ra những gì?
- Lúc tính xuôi, mỗi phép toán đã ghi lại các số cha và cách chia gradient.
- backward xếp các nút theo thứ tự topo và đặt gradient của loss bằng 1.
- Đi từ cuối về đầu, mỗi nút nhân gradient của mình với đạo hàm cục bộ rồi cộng dồn vào cha.
- Kết thúc thì mọi tham số có gradient, nhưng chưa bị chỉnh.
:::

:::hoi kt-1 tay
`y = x * x * x` với autograd. Biến x nhận gradient bao nhiêu lần?
- [x] 3 lần, từ hai phép nhân :: Phép nhân thứ nhất cho hai lần, phép thứ hai một lần. Cộng lại đúng 3x².
- [ ] 1 lần :: Chỉ khi x xuất hiện một lần.
- [ ] 2 lần :: Đếm lại: (x·x) rồi nhân x.
:::
