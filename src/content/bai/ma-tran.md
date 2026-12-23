---
title: Ma trận và phép nhân ma trận
phase: 4
order: 4
summary: Nhân ma trận chỉ là nhiều dot product xếp thành bảng. Một lớp mạng neural chính là một phép nhân như vậy.
pattern: mỗi ô là một dot product
needs: [dot-product]
mainTask: nhan-ma-tran
lab:
  id: nhan-ma-tran
  title: Nhân hai ma trận
  text: Từng ô kết quả lấy hàng nào của A, cột nào của B.
videos:
  - "XkY2DOUCWMU | Matrix multiplication as composition - Chapter 4, Essence of linear algebra | 3Blue1Brown | Cả video | Nhân hai ma trận là làm hai phép biến đổi liên tiếp. | Vì sao AB và BA thường khác nhau?"
sources:
  - "numpy.matmul | https://numpy.org/doc/stable/reference/generated/numpy.matmul.html | Luật shape của phép nhân ma trận, có cả trường hợp nhiều chiều"
  - "Mathematics for Machine Learning | https://mml-book.github.io/ | Chương 2, ma trận và phép nhân"
---

# 1. Ba cửa hàng, bốn món
> Bảng số lượng và bảng giá.

:::hoi doan-1 tay
Bảng A: 3 người, mỗi người mua bao nhiêu của 4 món. Bảng B: 4 món, giá ở 2 cửa hàng. Muốn biết mỗi người trả bao nhiêu ở mỗi cửa hàng thì kết quả là bảng mấy hàng mấy cột?
- [ ] 4 × 4 :: Món hàng chỉ là cái cầu nối, không còn trong câu trả lời.
- [x] 3 × 2 :: Mỗi người một hàng, mỗi cửa hàng một cột. Bạn vừa tính ra shape của phép nhân ma trận.
- [ ] 3 × 4 :: Đó là shape của bảng A.
:::

:::hoi nhac-1 tay
Nhắc bài Dot product. (2, 1) · (3, 5) bằng bao nhiêu?
- [x] 11 :: 2·3 + 1·5.
- [ ] (6, 5) :: Đó là nhân từng phần tử, chưa cộng lại. Dot product cho ra một số.
- [ ] 16 :: Kiểm tra lại từng cặp.
:::

# 2. Hóa đơn
> An mua 2 bánh, 1 trà. Bánh 3 nghìn, trà 5 nghìn.

Tiền của An là dot product của (số lượng) với (giá): 2·3 + 1·5 = 11.

Nhiều người, nhiều cửa hàng thì lặp lại đúng việc đó cho mỗi cặp (người, cửa hàng), rồi xếp vào bảng. **Phép nhân ma trận chỉ có vậy.**

# 3. Một luật về shape, bốn cách nhìn
> Hai số ở giữa phải bằng nhau, rồi biến mất.

## Tính tay một lần

$$
\begin{bmatrix} 2 & 1 \\ 0 & 3 \end{bmatrix} \begin{bmatrix} 3 & 4 \\ 5 & 1 \end{bmatrix} = \begin{bmatrix} 2{\cdot}3 + 1{\cdot}5 & 2{\cdot}4 + 1{\cdot}1 \\ 0{\cdot}3 + 3{\cdot}5 & 0{\cdot}4 + 3{\cdot}1 \end{bmatrix} = \begin{bmatrix} 11 & 9 \\ 15 & 3 \end{bmatrix}
$$

Ô ở hàng 1, cột 1: lấy **hàng 1** của ma trận trái đặt lên **cột 1** của ma trận phải, nhân từng cặp rồi cộng. Đó là một dot product. Bảng kết quả có bao nhiêu ô thì làm bấy nhiêu dot product.

**Đọc shape trước khi tính.** `(2, 3) @ (3, 5)`: hai số giữa là 3 và 3, khớp. Kết quả là hai số ngoài: `(2, 5)`. Còn `(2, 3) @ (2, 3)` thì 3 với 2 không khớp, báo lỗi ngay. Khi code AI báo lỗi shape, viết shape của từng thứ ra giấy là tìm được trong một phút.

**Đừng nhầm hai phép nhân:** `A * B` nhân từng ô với ô cùng vị trí, `A @ B` mới là nhân ma trận.


$$
\underset{(n,\,k)}{A} \; \underset{(k,\,m)}{B} = \underset{(n,\,m)}{C} \qquad C_{ij} = \sum_{t=1}^{k} A_{it} B_{tj}
$$

Cùng một phép tính, có bốn cách nhìn, mỗi cách có lúc tiện:

1. **Từng ô**: hàng $i$ của A dot với cột $j$ của B.
2. **Từng cột**: mỗi cột của C là tổ hợp tuyến tính các cột của A.
3. **Từng hàng**: mỗi hàng của C là tổ hợp các hàng của B. Attention ở Phase 7 dùng cách nhìn này.
4. **Biến đổi nối tiếp**: làm B trước, rồi làm A.

**Chuyển vị** $A^\top$ đổi hàng thành cột. Hay dùng để làm cho hai số ở giữa khớp nhau. Nhớ: $(AB)^\top = B^\top A^\top$.

Nhân được theo nhóm tùy ý, $(AB)C = A(BC)$, nhưng **không** được đổi chỗ: $AB \ne BA$.

:::hoi vi-sao tay
`x` có shape `(32, 784)`, muốn ra `(32, 10)`. Ma trận trọng số `W` trong `x @ W` phải có shape gì?
- [ ] (10, 784) :: 784 của x phải gặp 784 đứng **đầu** của W.
- [x] (784, 10) :: Hai số giữa là 784 khớp và biến mất. Hỏi shape trước, viết code sau.
- [ ] (32, 10) :: Đó là shape kết quả.
:::

# 4. Từng ô một
> Hàng của A nằm ngang, cột của B dựng đứng.

:::thuat khoa=nhan-ma-tran
## Nhân ma trận
goi: nhan(A, B)
nhap: A = [[2, 1, 0], [1, 3, 2]] :: Ma trận A
nhap: B = [[3, 4], [5, 1], [0, 2]] :: Ma trận B
mau: Nhân với ma trận đơn vị | A=[[2, 1], [7, 3]] | B=[[1, 0], [0, 1]]
mau: Đổi chỗ hai cột | A=[[1, 2], [3, 4]] | B=[[0, 1], [1, 0]]
mau: Hàng nhân cột | A=[[1, 2, 3]] | B=[[4], [5], [6]]
kiem: all(len(r) == len(A[0]) for r in A) and all(len(r) == len(B[0]) for r in B) :: Các hàng phải dài bằng nhau.
kiem: len(A[0]) == len(B) :: Số cột của A phải bằng số hàng của B.
kiem: len(A) <= 3 and len(B) <= 4 and len(B[0]) <= 3 :: Tối đa 3 hàng kết quả, 3 cột kết quả, 4 số ở giữa.
ve: bang A | o=(i, t) if t is not None else None | tu=[(i, x) for x in range(len(B))] if i is not None else [] | ten=A
ve: bang B | o=(t, j) if t is not None else None | tu=[(x, j) for x in range(len(B))] if j is not None else [] | ten=B
ve: bang C | o=(i, j) if j is not None else None | ten=C = AB
bien: tong
do: A = B = [[1] * n for _ in range(n)] | 1,2,4,6,8,12,16
---
#%%
def nhan(A, B):
    n, k, m = len(A), len(B), len(B[0])
    C, i, j, t, tong = [["" for _ in range(m)] for _ in range(n)], None, None, None, 0
    for i in range(n):  #= Với mỗi hàng của A
        for j in range(m):  #= Với mỗi cột của B
            tong, t = 0, None
            for t in range(k):  #= Nhân từng cặp rồi cộng dồn
                tong += A[i][t] * B[t][j]  #: Cộng {A[i][t]} × {B[t][j]}, được {tong}.  #+ phép nhân
            C[i][j] = tong  #= Ghi vào ô (i, j)  #: Ô ({i}, {j}) là dot product của hàng {i} và cột {j}: {tong}.
    return C
:::

Hai ma trận $n \times n$ cần $n^3$ phép nhân. Nhân ma trận là thứ GPU sinh ra để làm, và gần như toàn bộ thời gian train một LLM nằm ở đây.

# 5. Tự code: nhân ma trận
> Ba vòng lặp, và một lần kiểm tra shape.

:::code nhan-ma-tran
:::

# 6. Trong AI: một lớp mạng neural
> 32 ảnh, 784 điểm ảnh mỗi ảnh, 10 neuron. Một phép `@`.

:::chay lop_neural.py
import time
import numpy as np
r = np.random.default_rng(0)
x = r.random((32, 784))  #: 32 ảnh, mỗi ảnh 28×28 = 784 điểm trải thành một hàng.
W = r.normal(0, 0.1, (784, 10))  #: Trọng số: mỗi **cột** là trọng số của một neuron.
b = np.zeros(10)  #: Mỗi neuron một độ lệch.
z = x @ W + b  #: `(32, 784) @ (784, 10)` ra `(32, 10)`: mỗi ảnh có 10 điểm số. Cộng `(10,)` nhờ broadcasting.
print("đầu ra:", z.shape)
bang_tay = sum(x[3, i] * W[i, 7] for i in range(784))  #: Tính tay đúng một ô: ảnh số 3 với neuron số 7.
print(np.isclose(z[3, 7], bang_tay))  #: Khớp. So số thực thì dùng `isclose`, không dùng `==`.
A, B, v = r.random((600, 600)), r.random((600, 600)), r.random((600, 1))
t = time.perf_counter()
p = (A @ B) @ v  #: Nhân hai ma trận to trước: 600³ = 216 triệu phép.
t1 = time.perf_counter() - t
t = time.perf_counter()
q = A @ (B @ v)  #: Nhân với vector trước: mỗi lần chỉ 600² = 360 nghìn phép.
t2 = time.perf_counter() - t
print("cùng kết quả:", np.allclose(p, q), f"| (AB)v chậm hơn A(Bv) khoảng {t1 / t2:.0f} lần")
:::

$(AB)v$ tốn 600³ phép nhân, $A(Bv)$ chỉ tốn 2 · 600². LoRA ở Phase 7 dựa đúng vào mẹo này.

# 7. Lỗi hay gặp
> Nhầm hai dấu nhân.

:::hoi loi-1
`*` và `@` khác nhau. In ra gì?
```
import numpy as np
A = np.array([[1, 2], [3, 4]])
I = np.eye(2, dtype=int)
print((A * I).tolist(), (A @ I).tolist())
```
- [ ] [[1, 2], [3, 4]] [[1, 2], [3, 4]] :: Chỉ `@` mới giữ nguyên A khi gặp ma trận đơn vị.
- [x] [[1, 0], [0, 4]] [[1, 2], [3, 4]] :: `*` nhân từng ô với nhau. Hai ma trận vuông thì cả hai đều chạy nên lỗi này không báo gì.
- [ ] Báo lỗi shape :: Cả hai phép đều hợp lệ với 2 × 2.
:::

:::hoi loi-2 tay
`matmul: ... size 10 is different from 784`. Nhiều người thêm `.T` vào đâu đó cho hết lỗi. Vì sao đó là thói quen xấu?
- [ ] `.T` rất chậm với ma trận lớn, vì phải chép lại toàn bộ các số sang một vùng nhớ mới :: `.T` gần như miễn phí, chỉ đổi cách đọc.
- [x] Hết lỗi không có nghĩa là đúng, nhất là khi các chiều tình cờ bằng nhau :: Viết shape của từng mảng ra, đặt tên cho từng chiều (batch, đặc trưng), rồi mới quyết định chuyển vị cái nào.
- [ ] `.T` làm mất dữ liệu :: Không mất gì.
:::

# 8. Bài tập
> Bài cuối bạn đã gặp dạng này ở Phase 3.

:::baitap chuoi-shape luy-thua-ma-tran thu-tu-nhan
:::

# 9. Kiểm tra
> Tự nghĩ ra một ví dụ hóa đơn khác.

:::giaithich giai-thich
Vì sao khi nhân A với B, số cột của A phải bằng số hàng của B?
- Mỗi ô kết quả là dot product của một hàng A với một cột B.
- Dot product chỉ tính được khi hai dãy dài bằng nhau.
- Một hàng của A dài bằng số cột của A, một cột của B dài bằng số hàng của B.
- Sau khi cộng dồn thì chiều chung đó biến mất.
:::

:::hoi kt-1 tay
`Q` là `(5, 64)`, `K` là `(9, 64)`. Viết gì để ra bảng `(5, 9)` điểm giữa mọi cặp?
- [ ] Q @ K :: 64 gặp 9, không khớp.
- [x] Q @ K.T :: (5, 64) @ (64, 9) = (5, 9). Bạn vừa viết xong một nửa của attention.
- [ ] Q * K :: Broadcasting không ghép được 5 với 9.
:::
