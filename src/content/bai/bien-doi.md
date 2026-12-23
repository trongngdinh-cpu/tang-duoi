---
title: Ma trận là một phép biến đổi
phase: 4
order: 5
summary: Quay, kéo, lật, ép dẹt. Nhìn một ma trận và biết nó làm gì với không gian. Định thức đo điều gì.
pattern: mỗi cột là nơi một trục đi tới
needs: [ma-tran]
mainTask: ma-tran-tu-diem
lab:
  id: bien-doi
  title: Biến đổi lưới ô vuông
  text: Nhân từng góc của một hình với ma trận, xem hình đi đâu.
videos:
  - "kYB8IZa5AuE | Linear transformations and matrices - Chapter 3, Essence of linear algebra | 3Blue1Brown | Cả video | Hoạt hình đẹp nhất về ý: các cột của ma trận là nơi các trục đi tới. | Biết hai trục đi tới đâu thì vì sao biết được mọi điểm đi đâu?"
  - "Ip3X9LOh2dk | The determinant - Chapter 6, Essence of linear algebra | 3Blue1Brown | Cả video | Định thức là tỉ lệ thay đổi diện tích. | Định thức bằng 0 thì hình trông thế nào?"
sources:
  - "Mathematics for Machine Learning | https://mml-book.github.io/ | Chương 2.7 và 4.1, ánh xạ tuyến tính và định thức"
---

# 1. Hai mũi tên là đủ
> Bạn chỉ được hỏi hai câu.

:::hoi doan-1 tay
Một phép biến đổi giữ các đường thẳng vẫn thẳng, gốc đứng yên. Biết (1, 0) đi tới (2, 1) và (0, 1) đi tới (-1, 1). Điểm (3, 2) đi tới đâu?
- [ ] Không đủ thông tin :: Đủ rồi. (3, 2) là 3 lần mũi tên thứ nhất cộng 2 lần mũi tên thứ hai.
- [x] (4, 5) :: 3·(2, 1) + 2·(-1, 1). Biết hai trục đi đâu là biết mọi điểm đi đâu.
- [ ] (6, 2) :: Phải cộng cả phần của trục thứ hai vào.
:::

:::hoi nhac-1 tay
Nhắc bài Ma trận. Nhìn theo cột, `A @ x` là gì?
- [x] Tổ hợp các cột của A, với hệ số là các số trong x :: Đúng thứ vừa dùng ở câu trên.
- [ ] Nhân từng ô của A với ô tương ứng của x, rồi giữ nguyên shape :: Đó là `A * x`.
- [ ] Cột đầu tiên của A :: Chỉ khi x là (1, 0, 0...).
:::

# 2. Tấm cao su có kẻ ô
> Ghim gốc tọa độ lại, rồi kéo, xoay, bóp tấm cao su.

Miễn là các đường kẻ vẫn **thẳng**, **song song**, **cách đều** thì đó là một biến đổi tuyến tính. Mọi biến đổi như vậy viết được thành một ma trận, và ngược lại mỗi ma trận là một cách kéo tấm cao su.

Tự xoay thử. Chọn từng mẫu, rồi kéo thanh trượt để xem khối lập phương đi từ lúc đầu tới kết quả.

:::khung MaTran3D
:::

# 3. Đọc một ma trận trong hai giây
> Nhìn theo cột.

## Vì sao chỉ cần nhìn hai mũi tên

Mọi điểm $(x, y)$ đều viết được thành "đi x bước theo trục ngang, rồi y bước theo trục dọc":

$$
(x, y) = x \cdot (1, 0) + y \cdot (0, 1)
$$

Biến đổi tuyến tính không bẻ cong gì cả, nên biết **(1, 0) đi về đâu** và **(0, 1) đi về đâu** là biết mọi điểm đi về đâu. Hai câu trả lời đó chính là hai **cột** của ma trận.

Thử với quay 90 độ ngược chiều kim đồng hồ: $(1, 0)$ thành $(0, 1)$, còn $(0, 1)$ thành $(-1, 0)$. Xếp thành hai cột:

$$
R = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix} \qquad R \begin{bmatrix} 3 \\ 2 \end{bmatrix} = \begin{bmatrix} 0{\cdot}3 - 1{\cdot}2 \\ 1{\cdot}3 + 0{\cdot}2 \end{bmatrix} = \begin{bmatrix} -2 \\ 3 \end{bmatrix}
$$

Vẽ (3, 2) và (-2, 3) ra giấy: đúng là quay một góc vuông.

**Nhân hai ma trận là làm hai biến đổi liên tiếp**, đọc từ phải sang trái. $AB$ nghĩa là làm B trước. Đó là lý do $AB \ne BA$: quay rồi kéo khác với kéo rồi quay.


$$
\begin{bmatrix} 2 & -1 \\ 1 & 1 \end{bmatrix}
\quad\Rightarrow\quad
\text{trục } x \to (2, 1), \quad \text{trục } y \to (-1, 1)
$$

Vài ma trận nên nhận ra ngay:

$$
\underset{\text{quay góc }\theta}{\begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}}
\quad
\underset{\text{co giãn}}{\begin{bmatrix} a & 0 \\ 0 & b \end{bmatrix}}
\quad
\underset{\text{kéo nghiêng}}{\begin{bmatrix} 1 & k \\ 0 & 1 \end{bmatrix}}
\quad
\underset{\text{lật}}{\begin{bmatrix} -1 & 0 \\ 0 & 1 \end{bmatrix}}
$$

**Định thức (determinant)** là số lần diện tích được nhân lên. Với ma trận 2 × 2:

$$
\det \begin{bmatrix} a & b \\ c & d \end{bmatrix} = ad - bc
$$

Âm thì hình bị lật. **Bằng 0 thì cả mặt phẳng bị ép xuống một đường thẳng**, nhiều điểm chồng lên nhau, không có cách nào quay lại. Khác 0 thì có **ma trận nghịch đảo** $A^{-1}$ làm ngược lại: $A^{-1}A = I$.

:::hoi vi-sao tay
Vì sao `B @ A @ x` là làm A **trước**, B sau?
- [ ] Vì Python luôn tính các phép `@` từ phải sang trái, viết ngôn ngữ khác thì thứ tự có thể khác :: Python tính từ trái sang, nhưng phép nhân ma trận gộp nhóm nào cũng ra như nhau.
- [x] Vì x đứng cạnh A, nên A tác động vào x trước, B nhận kết quả đó :: Đọc biến đổi từ phải sang trái, giống f(g(x)).
- [ ] Vì B lớn hơn :: Kích thước không liên quan.
:::

# 4. Theo dõi một hình
> Từng góc của hình được nhân với ma trận.

:::thuat
## Biến đổi một hình
goi: bien_doi(M, hinh)
nhap: M = [[1, 1], [0, 1]] :: Ma trận M
nhap: hinh = [[0, 0], [2, 0], [2, 1], [1, 1], [1, 3], [0, 3]] :: Các góc của hình
mau: Quay 90 độ | M=[[0, -1], [1, 0]]
mau: Phóng to 1,5 lần | M=[[1.5, 0], [0, 1.5]]
mau: Lật gương | M=[[-1, 0], [0, 1]]
mau: Ép dẹt | M=[[1, 1], [0.5, 0.5]]
kiem: len(M) == 2 and all(len(r) == 2 and all(abs(x) <= 2 for x in r) for r in M) :: M là bảng 2 × 2, các số từ -2 tới 2.
kiem: 3 <= len(hinh) <= 8 and all(len(p) == 2 and all(abs(x) <= 3 for x in p) for p in hinh) :: 3 tới 8 góc, tọa độ từ -3 tới 3.
ve: mui [[M[0][0], M[1][0], "x"], [M[0][1], M[1][1], "y"]] | khung=6 | luoi=M | doan=[[*hinh[k], *hinh[(k + 1) % len(hinh)]] for k in range(len(hinh))] + [[*moi[k], *moi[k + 1]] for k in range(len(moi) - 1)] + ([[*moi[-1], *moi[0]]] if len(moi) == len(hinh) else []) | diem=[[*p, 0] for p in hinh] + [[*p, 1] for p in moi] | ten=Chấm xanh là hình cũ, chấm cam là hình mới
bien: moi, dinh_thuc
---
#%%
def bien_doi(M, hinh):
    moi = []
    for x, y in hinh:  #= Lấy từng góc của hình
        px = M[0][0] * x + M[0][1] * y
        py = M[1][0] * x + M[1][1] * y
        moi.append((round(px, 2), round(py, 2)))  #= Tọa độ mới: x lần cột 1 cộng y lần cột 2  #: Góc ({x}, {y}) đi tới {x}·({M[0][0]}, {M[1][0]}) + {y}·({M[0][1]}, {M[1][1]}) = {moi[-1]}.
    dinh_thuc = round(M[0][0] * M[1][1] - M[0][1] * M[1][0], 2)  #: Định thức {dinh_thuc}: diện tích gấp {abs(dinh_thuc)} lần.{" Hình bị ép thành một đường." if dinh_thuc == 0 else " Hình bị lật." if dinh_thuc < 0 else ""}  #? Diện tích hình mới so với hình cũ? | gấp {abs(dinh_thuc)} lần | gấp {abs(dinh_thuc) + 1} lần | gấp {abs(dinh_thuc) + 2.5} lần
    return moi
:::

# 5. Tự code: tìm lại ma trận
> Biết vài điểm đi từ đâu tới đâu, tìm ra phép biến đổi.

:::code ma-tran-tu-diem
:::

# 6. Trong AI: vì sao cần hàm phi tuyến
> Chồng một trăm lớp tuyến tính cũng chỉ bằng một lớp.

:::chay chong_lop.py
import numpy as np

r = np.random.default_rng(0)
x = r.normal(size=(5, 3))  #: 5 mẫu, mỗi mẫu 3 số.
W1, W2, W3 = r.normal(size=(3, 8)), r.normal(size=(8, 8)), r.normal(size=(8, 2))  #: Ba lớp: từ 3 lên 8, giữ 8, rồi xuống 2.
sau = x @ W1 @ W2 @ W3  #: Đi lần lượt qua ba lớp.
gop = W1 @ W2 @ W3  #: Nhân sẵn ba ma trận với nhau: ra **một** ma trận `(3, 2)`.
print("ba lớp tuyến tính bằng đúng một lớp:", np.allclose(sau, x @ gop), gop.shape)  #: Kết quả bằng nhau. Ba lớp với 104 tham số không làm được gì hơn một lớp 6 tham số.

relu = lambda z: np.maximum(z, 0)  #: Hàm phi tuyến: âm thì thành 0.
print("thêm ReLU ở giữa thì khác:         ", np.allclose(relu(relu(x @ W1) @ W2) @ W3, x @ gop))  #: Chen ReLU vào giữa thì không gộp lại được nữa, và đó chính là điều ta muốn.
:::

Ma trận chỉ biết kéo thẳng tấm cao su. Muốn bẻ cong không gian để tách hai nhóm điểm quấn vào nhau thì phải chen hàm phi tuyến vào giữa các lớp. Phase 6 sẽ làm điều này.

# 7. Lỗi hay gặp
> Định thức gần bằng 0 nguy hiểm hơn định thức bằng 0.

:::hoi loi-1 tay
Hai cột dữ liệu gần như trùng nhau (chiều cao theo cm và theo inch). Lấy nghịch đảo ma trận thì sao?
- [ ] Luôn báo lỗi `Singular matrix`, vì hai cột phụ thuộc nhau :: Chỉ báo khi định thức đúng bằng 0. Làm tròn nhỏ làm nó thành 0,0000001.
- [x] Chạy được, nhưng ra các số khổng lồ và rung lắc :: Đảo ngược một phép gần như ép dẹt thì mọi sai số nhỏ bị phóng to lên rất nhiều. Bỏ bớt cột trùng, hoặc thêm regularization.
- [ ] Không vấn đề gì :: Đây là nguyên nhân kinh điển của mô hình hồi quy có hệ số vô lý.
:::

:::hoi loi-2
Quay rồi kéo khác với kéo rồi quay. In ra gì?
```
import numpy as np
quay = np.array([[0, -1], [1, 0]])
keo = np.array([[2, 0], [0, 1]])
x = np.array([1, 0])
print(keo @ quay @ x, quay @ keo @ x)
```
- [x] [0 1] [0 2] :: Bên trái: quay trước thành (0, 1), kéo theo x không ảnh hưởng. Bên phải: kéo trước thành (2, 0), quay thành (0, 2).
- [ ] [0 2] [0 2] :: Thứ tự có ý nghĩa.
- [ ] [0 2] [0 1] :: Ngược rồi. Ma trận đứng gần x tác động trước.
:::

# 8. Bài tập
> Vẽ ra giấy trước khi viết code.

:::baitap quay-anh nghich-dao-2 dinh-thuc-n
:::

# 9. Kiểm tra
> Mở lại khung 3D, tự điền một ma trận chưa có trong mẫu.

:::giaithich giai-thich
Định thức bằng 0 nghĩa là gì, và vì sao khi đó không có ma trận nghịch đảo?
- Định thức là số lần diện tích hay thể tích được nhân lên.
- Bằng 0 nghĩa là không gian bị ép dẹt, mất đi ít nhất một chiều.
- Nhiều điểm khác nhau bị đưa về cùng một điểm.
- Nhìn kết quả không biết nó đến từ điểm nào nên không đảo ngược được.
:::

:::hoi kt-1 tay
Cột thứ hai của ma trận là (0, 3). Điều đó nói gì?
- [ ] Trục x bị kéo dài 3 lần :: Trục x ứng với cột thứ nhất.
- [x] Mũi tên (0, 1) đi tới (0, 3) :: Trục y giữ hướng, dài gấp 3.
- [ ] Định thức bằng 3 :: Còn phụ thuộc cột thứ nhất.
:::
