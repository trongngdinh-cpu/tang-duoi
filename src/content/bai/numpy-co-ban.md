---
title: NumPy, tính cả mảng một lúc
phase: 4
order: 1
summary: Shape, trục, broadcasting. Vì sao một dòng NumPy nhanh gấp trăm lần vòng lặp, và cách đọc lỗi shape.
pattern: nghĩ theo shape
needs: [list-tuple, bo-nho, cpu-gpu]
mainTask: truyen-rong
lab:
  id: broadcasting
  title: Broadcasting
  text: Hai mảng khác shape được cộng với nhau như thế nào, từng ô một.
videos:
  - "QUT1VHiLmmI | Python NumPy Tutorial for Beginners | freeCodeCamp.org | Vừa xem vừa gõ lại | Điểm qua các thao tác mảng hay dùng nhất. | Lấy lát cắt của mảng NumPy có tạo bản sao không?"
sources:
  - "NumPy, the absolute basics | https://numpy.org/doc/stable/user/absolute_beginners.html | Khái niệm mảng, shape, trục"
  - "Broadcasting | https://numpy.org/doc/stable/user/basics.broadcasting.html | Hai quy tắc của broadcasting"
---

# 1. Một triệu phép cộng
> Cộng 1 vào mỗi số trong một triệu số.

:::hoi doan-1 tay
So với vòng lặp `for` trên list, `mang + 1` của NumPy nhanh hơn khoảng bao nhiêu?
- [ ] Bằng nhau, đằng nào cũng một triệu phép cộng :: Số phép cộng bằng nhau, nhưng việc phụ quanh mỗi phép thì khác xa.
- [ ] Gấp đôi :: Hơn nhiều.
- [x] Vài chục lần trở lên :: Vòng lặp Python phải mở hộp từng object, hỏi kiểu, tạo object mới. NumPy chạy một vòng lặp C trên các số nằm liền nhau.
:::

:::hoi nhac-1 tay
Nhắc bài Bộ nhớ. List một triệu số nguyên của Python cất gì ở các ô liền nhau?
- [ ] Các số :: Các số nằm rải rác ở chỗ khác.
- [x] Địa chỉ của các object số :: Mỗi lần đọc phải nhảy tới một nơi khác. Mảng NumPy thì cất thẳng các số cạnh nhau.
- [ ] Tên biến :: Tên không nằm trong list.
:::

# 2. Khay trứng
> List là một giỏ hộp quà. Mảng NumPy là khay trứng.

Trong giỏ quà, mỗi hộp một kiểu, phải mở từng hộp mới biết bên trong. Trong khay trứng, ô nào cũng giống ô nào, xếp thẳng hàng. Muốn làm gì với cả khay thì làm một lượt.

Đổi lại, khay trứng chỉ đựng được trứng: mọi phần tử **cùng một kiểu** (`dtype`), và số ô mỗi hàng phải bằng nhau.

# 3. Shape là tất cả
> Chín phần mười lỗi khi viết AI là lỗi shape.

**Shape** là số ô theo từng chiều. `(3, 4)` là 3 hàng, 4 cột. `(32, 128, 768)` là 32 câu, mỗi câu 128 token, mỗi token 768 số.

**Trục (axis)** là chiều nào. `a.sum(axis=0)` gộp trục 0 lại, tức là trục 0 **biến mất**:

$$
(3, 4) \xrightarrow{\text{sum(axis=0)}} (4,) \qquad (3, 4) \xrightarrow{\text{sum(axis=1)}} (3,)
$$

**Broadcasting** cho phép tính với hai mảng khác shape. Luật chỉ có hai câu:

1. Viết hai shape thẳng hàng **từ bên phải**. Thiếu chiều bên trái thì coi như 1.
2. Mỗi cặp phải bằng nhau, hoặc có một bên là 1. Bên là 1 được lặp lại cho đủ.

$$
\begin{array}{rcc} & 3 & 4 \\ & 1 & 4 \\ \hline & 3 & 4 \end{array}
$$

:::hoi vi-sao tay
`(3, 4)` cộng với `(3,)` thì sao?
- [ ] Cộng mỗi hàng với một số :: Muốn vậy phải đổi `(3,)` thành `(3, 1)`.
- [x] Báo lỗi, vì so từ bên phải thì 4 gặp 3 :: Đây là lỗi hay gặp nhất. Sửa bằng `b[:, None]` hoặc `keepdims=True`.
- [ ] Tự thêm số 0 cho đủ :: NumPy không bịa số.
:::

# 4. Broadcasting từng ô
> Không có mảng nào bị nhân bản thật. NumPy chỉ đọc lại cùng một ô.

:::thuat
## Cộng hai mảng khác shape
goi: cong(a, b)
nhap: a = [[1, 2, 3], [4, 5, 6]] :: Mảng a
nhap: b = [[10, 20, 30]] :: Mảng b
mau: Cột cộng vào | b=[[100], [200]]
mau: Một số duy nhất | b=[[7]]
mau: Hai bên cùng bị lặp | a=[[1], [2], [3]] | b=[[10, 20]]
kiem: 1 <= len(a) <= 4 and 1 <= len(b) <= 4 and all(len(r) == len(a[0]) <= 4 for r in a) and all(len(r) == len(b[0]) <= 4 for r in b) :: Mỗi mảng tối đa 4 hàng, 4 cột, các hàng dài bằng nhau.
ve: bang a | o=(ia, ja) if ia is not None else None | ten=a
ve: bang b | o=(ib, jb) if ib is not None else None | ten=b
ve: bang ra | o=(i, j) if ia is not None else None | ten=Kết quả
bien: shape
---
#%%
def cong(a, b):
    ra, ia, ja, ib, jb, i, j, shape = [], None, None, None, None, 0, 0, None
    ha, ca, hb, cb = len(a), len(a[0]), len(b), len(b[0])
    for x, y in ((ca, cb), (ha, hb)):  #= So từng cặp chiều, từ phải sang  #: So hai số {x} và {y}.
        if x != y and 1 not in (x, y):  #: Phải bằng nhau, hoặc một bên là 1. || Không thỏa, dừng. || Hợp lệ.
            raise ValueError("shape không khớp")
    shape = (max(ha, hb), max(ca, cb))  #: Shape kết quả là {shape}.  #? Ô nào của b được dùng cho hàng cuối của kết quả? | hàng {hb - 1} của b | hàng {ha + hb} của b
    ra = [[""] * shape[1] for _ in range(shape[0])]
    for i in range(shape[0]):  #= Mỗi ô kết quả đọc một ô của a và một ô của b
        for j in range(shape[1]):
            ia, ja = i if ha > 1 else 0, j if ca > 1 else 0
            ib, jb = i if hb > 1 else 0, j if cb > 1 else 0
            ra[i][j] = a[ia][ja] + b[ib][jb]  #= Chiều nào bằng 1 thì luôn đọc ô 0  #: a[{ia}][{ja}] + b[{ib}][{jb}] = {ra[i][j]}  #+ phép cộng
    return ra
:::

Viết thẳng bằng NumPy, để ý shape in ra:

:::chay shape.py
import numpy as np

a = np.arange(12).reshape(3, 4)
print(a)
print("tổng theo cột ", a.sum(axis=0), a.sum(axis=0).shape)
print("tổng theo hàng", a.sum(axis=1), a.sum(axis=1).shape)
giu = a.sum(axis=1, keepdims=True)
print("giữ chiều     ", giu.shape)
print((a / giu).round(2))               # mỗi hàng cộng lại bằng 1
print("lọc           ", a[a % 2 == 0])  # mặt nạ True/False
try:
    a / a.sum(axis=1)
except ValueError as e:
    print("lỗi:", e)
:::

# 5. Tự code: tính shape sau broadcasting
> Tự viết được luật thì đọc lỗi nào cũng hiểu.

:::code truyen-rong
:::

# 6. Trong AI: chuẩn hóa dữ liệu
> Một dòng NumPy, chạy cho mọi cột cùng lúc.

:::chay chuan_hoa.py
import numpy as np, time

r = np.random.default_rng(0)
X = np.c_[r.normal(170, 8, 5000), r.normal(60, 12, 5000), r.integers(18, 70, 5000)]   # cao, nặng, tuổi
Z = (X - X.mean(axis=0)) / X.std(axis=0)       # (5000, 3) trừ (3,) rồi chia (3,)
print("trước:", X.mean(axis=0).round(1), X.std(axis=0).round(1))
print("sau:  ", Z.mean(axis=0).round(6) + 0, Z.std(axis=0).round(6))

ds = list(range(200_000)); m = np.array(ds)
t = time.perf_counter(); [x * 2 + 1 for x in ds]; cham = time.perf_counter() - t
t = time.perf_counter(); m * 2 + 1; nhanh = time.perf_counter() - t
print(f"vòng lặp chậm hơn khoảng {cham / nhanh:.0f} lần trên máy bạn")
:::

# 7. Lỗi hay gặp
> Hai lỗi không báo gì, chỉ cho kết quả lạ.

:::hoi loi-1
Cắt mảng NumPy có tạo bản sao không? In ra gì?
```
import numpy as np
a = np.array([1, 2, 3, 4])
b = a[:2]
b[0] = 99
print(a[0])
```
- [ ] 1 :: Với list thì đúng, vì cắt list tạo list mới.
- [x] 99 :: Cắt mảng NumPy cho một **view**, vẫn là vùng nhớ cũ. Muốn bản riêng thì thêm `.copy()`.
- [ ] 2 :: Ô đầu tiên là ô 0.
:::

:::hoi loi-2
Trừ hai mảng tưởng là cùng shape. In ra gì?
```
import numpy as np
that = np.array([1.0, 2.0, 3.0])
doan = np.array([[1.0], [2.0], [3.0]])
print((that - doan).shape)
```
- [ ] (3,) :: Hai shape là `(3,)` và `(3, 1)`.
- [x] (3, 3) :: Broadcasting lặng lẽ tạo bảng 3 × 3. Lấy trung bình bình phương của nó ra một loss sai mà không có lỗi nào. Hãy `assert a.shape == b.shape` trước khi tính loss.
- [ ] (3, 1) :: Chiều cuối 3 gặp 1 thì thành 3.
:::

# 8. Bài tập
> Không dùng vòng lặp `for` trong ba bài này.

:::baitap mot-nong softmax-hang khoang-cach-cap
:::

# 9. Kiểm tra
> Che bài lại, viết hai luật của broadcasting ra giấy.

:::giaithich giai-thich
Hai mảng shape `(8, 1, 6)` và `(7, 1)` cộng được với nhau không? Kết quả có shape gì, vì sao?
- So từ bên phải: 6 với 1, 1 với 7, 8 với chỗ trống.
- Mỗi cặp bằng nhau hoặc có một bên là 1 nên hợp lệ.
- Bên bằng 1 được lặp lại cho đủ.
- Kết quả là (8, 7, 6).
:::

:::hoi kt-1 tay
`x` có shape `(32, 10)`. `x.mean(axis=0)` có shape gì?
- [ ] (32,) :: Đó là khi gộp trục 1.
- [x] (10,) :: Trục 0 bị gộp mất, còn lại trục 1. Nhớ: axis nào ghi ra thì trục đó biến mất.
- [ ] (1, 10) :: Chỉ khi có thêm `keepdims=True`.
:::
