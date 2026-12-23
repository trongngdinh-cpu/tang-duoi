---
title: Trị riêng, vector riêng và PCA
phase: 4
order: 7
summary: Hướng nào không bị xoay khi nhân với ma trận. Dùng nó để tìm ra chiều quan trọng nhất của dữ liệu.
pattern: nhân đi nhân lại cho lộ ra hướng chính
needs: [khong-gian-hang]
mainTask: nhan-lap
lab:
  id: tri-rieng
  title: Nhân đi nhân lại
  text: Vector nào cũng dần quay về cùng một hướng. Hướng đó là vector riêng lớn nhất.
videos:
  - "PFDu9oVAE-g | Eigenvectors and eigenvalues - Chapter 14, Essence of linear algebra | 3Blue1Brown | Cả video | Hình dung vector riêng là những đường không bị xoay. | Phép quay 90 độ có vector riêng thật nào không?"
  - "FgakZw6K1QQ | StatQuest: Principal Component Analysis (PCA), Step-by-Step | StatQuest with Josh Starmer | Xem sau khi làm bài PCA | Đi từng bước trên một ví dụ nhỏ, có vẽ hình. | Vì sao phải trừ trung bình trước?"
sources:
  - "The PageRank Citation Ranking | http://ilpubs.stanford.edu:8090/422/ | PageRank là vector riêng của ma trận liên kết"
  - "Mathematics for Machine Learning | https://mml-book.github.io/ | Chương 4.2 và 10, trị riêng và PCA"
---

# 1. Quả địa cầu quay
> Mọi điểm đều dịch chuyển. Trừ một đường.

:::hoi doan-1 tay
Khi quả địa cầu quay, những điểm nào không đổi hướng nhìn từ tâm?
- [ ] Các điểm trên xích đạo :: Chúng chạy nhanh nhất.
- [x] Các điểm trên trục quay :: Trục quay là hướng đặc biệt của phép quay. Mỗi phép biến đổi đều có thể có những hướng đặc biệt như vậy.
- [ ] Không có điểm nào :: Có trục Bắc Nam.
:::

:::hoi nhac-1 tay
Nhắc bài Biến đổi. Ma trận `[[2, 0], [0, 1]]` làm gì?
- [x] Kéo dài gấp đôi theo trục x, giữ nguyên trục y :: Hai hướng x và y chỉ co giãn, không bị xoay. Chúng là hai vector riêng, với trị riêng 2 và 1.
- [ ] Quay 90 độ :: Đó là `[[0, -1], [1, 0]]`.
- [ ] Ép dẹt :: Định thức bằng 2.
:::

# 2. Vết nhăn trên tấm vải
> Kéo căng tấm vải theo một hướng, các vết nhăn nằm dọc theo hướng kéo.

Kéo một lần thì chưa rõ. Kéo đi kéo lại mười lần thì mọi thứ trên vải đều duỗi theo hướng đó. Hướng bị kéo mạnh nhất "nuốt" hết các hướng khác.

Đó vừa là định nghĩa, vừa là cách tính: muốn tìm hướng chính của một ma trận, cứ **nhân nó đi nhân lại**.

# 3. Hướng chỉ co giãn
> Một phương trình ngắn.

## Tính tay một lần

$A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$. Thử vài vector:

- $A \cdot (1, 0) = (2, 1)$. Hướng đã đổi, nên $(1, 0)$ không phải vector riêng.
- $A \cdot (1, 1) = (3, 3) = 3 \cdot (1, 1)$. Cùng hướng, dài gấp 3. Đây là vector riêng, trị riêng **3**.
- $A \cdot (1, -1) = (1, -1)$. Giữ nguyên hoàn toàn. Vector riêng, trị riêng **1**.

Giờ lấy vector bất kỳ, ví dụ $(1, 0)$. Nó tách được thành $\frac{1}{2}(1, 1) + \frac{1}{2}(1, -1)$. Nhân với A mười lần thì phần thứ nhất to lên $3^{10} = 59049$ lần, phần thứ hai đứng yên. Kết quả gần như chỉ còn hướng $(1, 1)$.

Đó là toàn bộ lý do cách "nhân đi nhân lại" hoạt động: **trị riêng lớn nhất thắng theo cấp số nhân**.


$$
A v = \lambda v
$$

$v$ là **vector riêng (eigenvector)**: nhân với A mà vẫn cùng hướng. $\lambda$ là **trị riêng (eigenvalue)**: nó dài ra bao nhiêu lần.

Ma trận **đối xứng** (hàng i cột j bằng hàng j cột i) đặc biệt đẹp: các vector riêng vuông góc với nhau, thành một bộ trục mới, và trên bộ trục đó ma trận chỉ còn là co giãn.

**PCA** dùng đúng điều này. Lấy ma trận hiệp phương sai của dữ liệu (đối xứng), vector riêng có trị riêng lớn nhất là hướng dữ liệu **trải rộng nhất**. Giữ vài hướng đầu, bỏ phần còn lại, ta nén dữ liệu mà mất ít thông tin nhất.

:::hoi vi-sao tay
Dữ liệu 50 cột, ba trị riêng đầu chiếm 95% tổng. Nghĩa là gì?
- [ ] Chỉ 3 trong 50 cột là có ích, có thể xóa hẳn 47 cột còn lại mà không mất gì :: Ba hướng đó là **tổ hợp** của cả 50 cột, không phải 3 cột nào có sẵn.
- [x] Dữ liệu gần như nằm trên một không gian 3 chiều, chiếu xuống đó thì mất rất ít :: Dùng để vẽ hình, để nén, để giảm nhiễu.
- [ ] Mô hình sẽ đúng 95% :: Trải rộng nhiều không có nghĩa là có ích cho việc dự đoán.
:::

# 4. Nhân đi nhân lại
> Bắt đầu từ hướng nào cũng được.

:::thuat khoa=nhan-lap
## Power iteration
goi: tim_huong(A, v)
nhap: A = [[2, 1], [1, 3]] :: Ma trận A
nhap: v = [1, -0.4] :: Vector lúc đầu
mau: Bắt đầu từ hướng khác | v=[-1, 0]
mau: Hai trị riêng gần nhau, chậm | A=[[2, 0], [0, 1.8]] | v=[1, 1]
mau: Phép quay, không bao giờ dừng | A=[[0, -1], [1, 0]] | v=[1, 0]
kiem: len(A) == 2 and all(len(r) == 2 for r in A) and len(v) == 2 and any(v) and max(abs(x) for r in A for x in r) <= 4 :: A là bảng 2 × 2 với các số từ -4 tới 4, v khác vector 0.
ve: mui [[*v, "v"], [*w, "Av"]] if w else [[*v, "v"]] | khung=4 | luoi=A | ten=Lưới xanh là không gian sau khi nhân với A
ve: duong {"độ lệch hướng": lech} | ten=Góc giữa v và Av, tính bằng độ
bien: lan, tri_rieng
---
import math
#%%
def tim_huong(A, v):
    d = math.hypot(*v)
    v, w, lech, tri_rieng, lan = [round(x / d, 3) for x in v], None, [], 0, 0
    for lan in range(1, 13):  #= Lặp lại nhiều lần
        w = [round(A[0][0] * v[0] + A[0][1] * v[1], 3), round(A[1][0] * v[0] + A[1][1] * v[1], 3)]  #= Nhân với A
        tri_rieng = round(v[0] * w[0] + v[1] * w[1], 3)
        lech.append(round(abs(math.degrees(math.atan2(v[0] * w[1] - v[1] * w[0], tri_rieng))), 2))  #= Đo xem hướng còn đổi không  #: Lần {lan}: Av lệch v {lech[-1]} độ, kéo dài khoảng {tri_rieng} lần.
        if lech[-1] < 0.1:  #= Không đổi nữa thì đó là vector riêng
            break  #: Hướng không đổi nữa. Vector riêng là {tuple(v)}, trị riêng khoảng {tri_rieng}.
        d = math.hypot(*w)
        v = [round(x / d, 3) for x in w]  #= Chuẩn hóa rồi lặp tiếp  #: Chuẩn hóa Av để làm v cho lần sau.
    return v, tri_rieng
:::

# 5. Tự code: tìm hướng chính
> Không dùng `np.linalg.eig`.

:::code nhan-lap
:::

# 6. Trong AI: nhìn dữ liệu nhiều chiều bằng PCA
> 64 điểm ảnh mỗi chữ số, ép xuống 2 số.

:::chay pca_chu_so.py
import numpy as np
from sklearn.datasets import load_digits
X, y = load_digits(return_X_y=True)  #: 1797 ảnh chữ số 8×8, mỗi ảnh là 64 số. `y` là đáp án, ta sẽ **không** đưa cho PCA.
Z = X - X.mean(axis=0)  #: Trừ trung bình, để "trải rộng" được đo quanh tâm chứ không quanh gốc tọa độ.
C = Z.T @ Z / (len(Z) - 1)  #: Ma trận **hiệp phương sai** 64×64: ô (i, j) cho biết điểm ảnh i và j có hay cùng sáng không.
tri, vec = np.linalg.eigh(C)  #: Tìm trị riêng và vector riêng. `eigh` dành cho ma trận đối xứng, trả về theo thứ tự tăng dần.
tri, vec = tri[::-1], vec[:, ::-1]  #: Lật lại cho lớn nhất đứng trước. Mỗi **cột** của `vec` là một hướng.
print("2 hướng đầu giữ", f"{tri[:2].sum() / tri.sum():.0%}", "| 20 hướng đầu giữ", f"{tri[:20].sum() / tri.sum():.0%}")  #: Trị riêng chính là phương sai theo hướng đó, nên chia cho tổng ra phần thông tin giữ được.
P = Z @ vec[:, :2]  #: Chiếu mỗi ảnh lên hai hướng đầu: 64 số còn 2 số.
for so in (0, 1, 4, 6):
    x, yy = P[y == so].mean(axis=0)  #: Giờ mới dùng đáp án, để xem các ảnh cùng một số có nằm gần nhau không.
    print(f"tâm của số {so}: ({x:6.1f}, {yy:6.1f})")
:::

Không ai nói cho PCA biết ảnh nào là số mấy, vậy mà tâm của các chữ số vẫn tách xa nhau.

# 7. Lỗi hay gặp
> Quên một phép trừ thì cả kết quả lệch.

:::hoi loi-1 tay
Quên trừ trung bình trước khi làm PCA. Hướng đầu tiên thường chỉ vào đâu?
- [ ] Hướng trải rộng nhất, như bình thường :: Chỉ đúng khi dữ liệu nằm quanh gốc tọa độ.
- [x] Từ gốc tọa độ tới tâm của đám dữ liệu :: Khi chưa trừ, "xa gốc" bị hiểu nhầm thành "trải rộng".
- [ ] Vuông góc với trục x :: Không có lý do gì.
:::

:::hoi loi-2 tay
Một cột tính bằng gam, các cột khác tính bằng mét. PCA không chuẩn hóa sẽ thế nào?
- [x] Hướng đầu gần như chỉ là cột gam :: Số lớn thì phương sai lớn. Đổi đơn vị mà đổi kết quả thì phải đưa về cùng thang trước, trừ khi các cột vốn cùng đơn vị.
- [ ] Không ảnh hưởng, PCA tự lo :: PCA chỉ nhìn các con số.
- [ ] Báo lỗi :: Không có lỗi nào.
:::

# 8. Bài tập
> Bài giữa là thuật toán đã làm nên Google.

:::baitap la-vector-rieng xep-hang-trang pca
:::

# 9. Kiểm tra
> Kể lại bằng hình ảnh tấm vải.

:::giaithich giai-thich
Vector riêng là gì, và vì sao nhân đi nhân lại với ma trận lại tìm ra vector riêng lớn nhất?
- Vector riêng là hướng không bị xoay, chỉ dài ra hay ngắn lại.
- Mọi vector đều viết được thành tổ hợp của các vector riêng.
- Mỗi lần nhân, phần theo hướng có trị riêng lớn dài ra nhanh hơn.
- Sau nhiều lần, phần đó lấn át hết các phần khác.
:::

:::hoi kt-1 tay
Vì sao phải chuẩn hóa sau mỗi lần nhân?
- [ ] Để đổi hướng của vector ở mỗi lượt, nếu không nó sẽ đứng yên mãi :: Chuẩn hóa không đổi hướng.
- [x] Để số không phình to tới tràn, hoặc nhỏ dần về 0 :: Trị riêng 3 thì sau 1 000 lần là 3^1000. Mạng neural sâu cũng gặp đúng chuyện này, gọi là exploding và vanishing gradient.
- [ ] Để kết quả là số nguyên :: Không liên quan.
:::
