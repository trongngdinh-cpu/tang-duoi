---
title: Đạo hàm riêng và gradient
phase: 4
order: 9
summary: Hàm có nhiều đầu vào thì mỗi đầu vào một độ dốc. Gom lại thành mũi tên chỉ hướng lên dốc nhanh nhất.
pattern: giữ yên mọi thứ, nhích một thứ
needs: [dao-ham, dot-product]
mainTask: gradient-so
lab:
  id: gradient
  title: Nhích từng biến
  text: Tính gradient bằng cách nhích lần lượt từng đầu vào, rồi đi thử theo nhiều hướng.
videos:
  - "tIpKfDc295M | Gradient | Khan Academy | Cả video | Tính gradient từng bước trên một hàm hai biến. | Gradient là một số hay một vector?"
sources:
  - "Mathematics for Machine Learning | https://mml-book.github.io/ | Chương 5.2 tới 5.4, đạo hàm riêng, gradient của hàm nhiều biến"
---

# 1. Bàn trộn âm thanh
> Tám cái núm. Vặn núm nào, vặn về phía nào thì hay hơn?

:::hoi doan-1 tay
Muốn biết núm số 3 ảnh hưởng thế nào tới âm thanh, bạn làm gì?
- [ ] Vặn cả tám núm cùng một lúc rồi nghe xem khác gì so với ban đầu :: Khi đó không biết thay đổi do núm nào.
- [x] Giữ yên bảy núm kia, vặn nhẹ núm số 3 rồi nghe :: Đó là đạo hàm riêng: nhích một biến, giữ yên các biến còn lại.
- [ ] Vặn núm số 3 hết cỡ :: Đi quá xa thì không còn biết quanh chỗ đang đứng thế nào.
:::

:::hoi nhac-1 tay
Nhắc bài Dot product. Vector `u` dài 1. `g · u` lớn nhất khi nào?
- [x] Khi u cùng hướng với g :: g · u = ‖g‖ cos θ, lớn nhất khi θ = 0. Câu này sẽ giải thích vì sao gradient chỉ hướng dốc nhất.
- [ ] Khi u vuông góc với g :: Khi đó bằng 0.
- [ ] Khi u ngược hướng g :: Khi đó nhỏ nhất.
:::

# 2. Trên sườn đồi
> Bây giờ có thể đi mọi hướng, không chỉ trái phải.

Bước nhẹ về hướng đông: lên 2. Bước nhẹ về hướng bắc: xuống 1. Hai con số (2, -1) đủ để biết độ dốc theo **mọi** hướng, và mũi tên (2, -1) chính là hướng dốc lên nhanh nhất.

Muốn xuống nhanh nhất? Quay lưng lại với mũi tên đó.

# 3. Gradient
> Gom các đạo hàm riêng thành một vector.

## Tính tay một lần

$f(x, y) = x^2 y + 3y$. Đứng tại điểm $(2, 1)$, ta hỏi hai câu riêng: nhích $x$ thì $f$ đổi bao nhiêu, và nhích $y$ thì $f$ đổi bao nhiêu.

- Theo $x$, coi $y$ đứng yên như một con số: đạo hàm là $2xy = 4$.
- Theo $y$, coi $x$ đứng yên: đạo hàm là $x^2 + 3 = 7$.

Xếp hai câu trả lời thành một vector: $(4, 7)$. Đó là **gradient** tại điểm này. Đọc là: nhích $x$ thêm 0,01 thì $f$ tăng khoảng 0,04, nhích $y$ thêm 0,01 thì tăng khoảng 0,07.

Muốn **giảm** $f$ nhanh nhất thì đi theo $(-4, -7)$: trừ vào cả hai, và trừ vào $y$ nhiều hơn vì $y$ có ảnh hưởng mạnh hơn.

## Công thức

$$
\nabla f = \left( \frac{\partial f}{\partial x_1}, \frac{\partial f}{\partial x_2}, \dots, \frac{\partial f}{\partial x_n} \right)
$$

Dấu $\nabla$ đọc là "nabla" hay "gradient". Dấu $\partial$ đọc là "đạo hàm riêng", nhắc rằng các biến khác đang được giữ yên. Với ví dụ ở trên:

$$
\frac{\partial f}{\partial x} = 2xy \qquad \frac{\partial f}{\partial y} = x^2 + 3
$$

Đi một bước nhỏ $u$ thì $f$ đổi khoảng $\nabla f \cdot u$. Dot product lớn nhất khi hai vector cùng hướng, nên $\nabla f$ là hướng **tăng** nhanh nhất, $-\nabla f$ là hướng **giảm** nhanh nhất.

Một công thức sẽ dùng suốt. $X$ là bảng dữ liệu $n$ dòng $d$ cột, $w$ là $d$ trọng số, $y$ là $n$ đáp án. Với loss bình phương $L = \frac{1}{n}\|Xw - y\|^2$,

$$
\nabla_w L = \frac{2}{n} X^\top (Xw - y)
$$

Kiểm tra shape: $X^\top$ là $(d, n)$, sai số là $(n,)$, ra $(d,)$, đúng bằng shape của $w$. **Gradient luôn cùng shape với thứ ta đang chỉnh.**

:::hoi vi-sao tay
Mô hình có 7 tỉ trọng số. Tính gradient bằng cách nhích từng trọng số thì cần chạy mô hình bao nhiêu lần?
- [ ] 1 lần, vì mọi trọng số được nhích cùng một lúc :: Mỗi lần nhích chỉ biết thêm về một trọng số.
- [x] Hơn 7 tỉ lần cho mỗi bước học :: Không khả thi. Bài sau, chain rule, sẽ tính tất cả trong khoảng hai lần chạy.
- [ ] 7 lần :: 7 tỉ, không phải 7.
:::

**Một mạng neural có 7 tỷ trọng số thì gradient là một vector 7 tỷ số.** Mỗi số nói: trọng số này nên tăng hay giảm, và quan trọng cỡ nào. Không ai vẽ được, nhưng ý nghĩa từng con số thì y hệt ví dụ hai biến ở trên.

# 4. Nhích từng biến
> Tính gradient rồi thử đi vài hướng.

:::thuat khoa=gradient-so
## Gradient và các hướng đi
goi: xem(p)
nhap: p = [2, 1] :: Đứng tại điểm (x, y)
mau: Chỗ khác | p=[-2, 1.5]
mau: Đúng đáy | p=[0, 0]
kiem: len(p) == 2 and all(abs(x) <= 3 for x in p) :: Hai số từ -3 tới 3.
ve: mui mui | khung=5 | diem=vong | ten=Các vòng elip là những nơi có cùng f(x, y) = x² + 2y²
ve: tu bang | sang=huong | ten=Đi một bước dài 0,1 thì f đổi bao nhiêu
bien: g
---
import math
#%%
def f(x, y):
    return x * x + 2 * y * y
vong = [[c * math.cos(t / 14 * math.pi), c / 2 ** 0.5 * math.sin(t / 14 * math.pi), 2] for c in (1.2, 2.4, 3.6) for t in range(28)]
def xem(p):
    h, g, mui, bang, huong = 1e-5, [], [], {}, None
    for i in range(2):  #= Với mỗi biến
        a, b = list(p), list(p)
        a[i], b[i] = p[i] + h, p[i] - h  #= Nhích đúng biến đó, giữ yên biến kia
        g.append(round((f(*a) - f(*b)) / (2 * h), 3))  #: Nhích {"xy"[i]}, giữ yên {"yx"[i]}: đạo hàm riêng theo {"xy"[i]} là {g[i]}.
    d = math.hypot(*g)
    if d == 0:  #= Gradient bằng 0 là chỗ bằng phẳng
        return g  #: Gradient bằng (0, 0). Mặt đất bằng phẳng, đây là đáy.
    mui.append([*p, p[0] + g[0] / d * 1.5, p[1] + g[1] / d * 1.5, "gradient"])  #: Gom lại: gradient là {tuple(g)}.  #? Đi hướng nào thì f giảm nhanh nhất? | ngược hướng gradient | cùng hướng gradient | vuông góc với gradient
    for huong, goc in (("cùng hướng", 0), ("lệch 60°", 60), ("vuông góc", 90), ("ngược hướng", 180)):  #= Thử đi vài hướng, cùng một độ dài
        t = math.atan2(g[1], g[0]) + math.radians(goc)
        q = [p[0] + 0.1 * math.cos(t), p[1] + 0.1 * math.sin(t)]
        bang[huong] = round(f(*q) - f(*p), 3)  #: Đi {huong}: f đổi {bang[huong]}.
    return g
:::

Đi vuông góc với gradient thì $f$ gần như không đổi: bạn đang đi dọc theo một vòng elip, tức là đi vòng quanh sườn đồi ở cùng độ cao.

# 5. Tự code: gradient cho mọi hàm
> Chậm, nhưng luôn đúng. Đây là trọng tài cho mọi công thức bạn tự viết sau này.

:::code gradient-so
:::

# 6. Trong AI: gradient của hồi quy tuyến tính
> Công thức ở bước 3, viết bằng một dòng, rồi nhờ trọng tài kiểm tra.

:::chay gradient_hoi_quy.py
import numpy as np
r = np.random.default_rng(0)
X = np.c_[r.normal(size=(100, 3)), np.ones(100)]  #: 100 mẫu, 3 đặc trưng, thêm một cột toàn số 1. Trọng số của cột này chính là độ lệch, nhờ vậy khỏi viết riêng.
that = np.array([2.0, -1.0, 0.5, 3.0])  #: Bộ trọng số thật mà máy phải tìm ra.
y = X @ that + 0.1 * r.normal(size=100)  #: Đáp án, có thêm chút nhiễu như dữ liệu thật.
def L(w):  #: Loss: trung bình của bình phương sai số.
    return ((X @ w - y) ** 2).mean()
def dao_ham(w):  #: Công thức ở bước 3. `X @ w - y` là sai số của từng mẫu, nhân `X.T` để gom về từng trọng số.
    return 2 / len(X) * X.T @ (X @ w - y)
w = np.zeros(4)  #: Bắt đầu từ toàn số 0.
may_do = np.array([(L(w + 1e-5 * e) - L(w - 1e-5 * e)) / 2e-5 for e in np.eye(4)])  #: `np.eye(4)` là ma trận đơn vị, mỗi hàng chỉ có một số 1. Nhờ vậy mỗi lượt chỉ nhích đúng một trọng số.
print("công thức:", dao_ham(w).round(4))
print("máy đo:   ", may_do.round(4))  #: Hai dòng phải giống nhau thì mới tin công thức.
for buoc in range(200):
    w -= 0.1 * dao_ham(w)  #: Đi ngược gradient, mỗi bước dài 0.1 lần độ dốc.
print("sau 200 bước:", w.round(2), "| thật:", that, "| loss", round(L(w), 4))
:::

Vậy là bạn đã train xong mô hình đầu tiên.

# 7. Lỗi hay gặp
> Shape cho biết sai trước cả khi chạy.

:::hoi loi-1 tay
Viết gradient thành `X @ (X @ w - y)` và báo lỗi shape. Sửa thế nào cho **đúng**, không chỉ cho hết lỗi?
- [ ] Thêm `.reshape(-1)` hoặc `.T` vào từng chỗ, thử tới khi nào phép nhân chạy được không báo lỗi nữa :: Hết lỗi nhưng có thể sai nghĩa.
- [x] Gradient phải có shape của w là (d,), nên cần (d, n) @ (n,), tức là `X.T @ ...` :: Shape dẫn thẳng tới công thức đúng.
- [ ] Đổi thứ tự thành `(X @ w - y) @ w` :: Kết quả là một phép tính vô nghĩa.
:::

:::hoi loi-2
Sửa thẳng vào vector khi nhích. In ra gì?
```
import numpy as np
w = np.array([1.0, 2.0])
nhich = w
nhich[0] += 0.5
print(w[0])
```
- [ ] 1.0 :: `nhich = w` không chép gì cả.
- [x] 1.5 :: Hai tên cùng một mảng. Khi tính gradient bằng máy phải `w.copy()`, không thì các biến sau bị tính ở sai chỗ.
- [ ] 0.5 :: 1.0 cộng thêm 0.5.
:::

# 8. Bài tập
> Dùng hàm ở bước 5 để tự chấm bài thứ hai.

:::baitap dao-ham-huong gradient-hoi-quy ma-tran-jacobi
:::

# 9. Kiểm tra
> Nghĩ về bàn trộn âm thanh.

:::giaithich giai-thich
Vì sao hướng của gradient là hướng làm hàm tăng nhanh nhất?
- Đi một bước nhỏ u thì hàm đổi khoảng gradient dot u.
- Dot product bằng tích độ dài nhân cosine của góc giữa hai vector.
- Với các bước cùng độ dài, cosine lớn nhất khi hai vector cùng hướng.
- Vì vậy muốn giảm nhanh nhất thì đi ngược lại.
:::

:::hoi kt-1 tay
`f(x, y) = x·y + y²`. Đạo hàm riêng theo x tại (3, 5)?
- [x] 5 :: Coi y là hằng số: (xy)' = y = 5, còn y² không đổi khi x nhích.
- [ ] 13 :: Đó là đạo hàm riêng theo y: x + 2y.
- [ ] 15 :: Đó là x·y.
:::
