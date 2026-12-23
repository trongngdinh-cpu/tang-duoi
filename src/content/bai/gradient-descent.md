---
title: Gradient descent
phase: 4
order: 11
summary: Lăn xuống dốc từng bước. Learning rate quyết định bạn tới đáy, bò mãi không tới, hay văng ra ngoài.
pattern: đi ngược gradient, bước nhỏ, lặp lại
needs: [gradient]
mainTask: gradient-descent
lab:
  id: gradient-descent
  title: Đi xuống đáy một thung lũng
  text: Đường đi của gradient descent với từng learning rate.
videos:
  - "IHZwWFHWa-w | Gradient descent, how neural networks learn - Deep Learning Chapter 2 | 3Blue1Brown | Từ đầu tới khi nói về mạng nhận chữ số | Gradient descent trong không gian 13 000 chiều vẫn là câu chuyện viên bi lăn xuống. | Vì sao phải lấy trung bình loss trên nhiều mẫu?"
  - "sDv4f4s2SB8 | Gradient Descent, Step-by-Step | StatQuest with Josh Starmer | Cả video, khoảng 24 phút | Tính tay từng bước trên một ví dụ có hai tham số. | Bước đi tự nhỏ lại khi gần tới đáy, vì sao?"
sources:
  - "Convergence of gradient descent, CS229 notes | https://cs229.stanford.edu/main_notes.pdf | Chương 1, thuật toán LMS và cách chọn learning rate"
---

# 1. Bịt mắt xuống núi
> Bạn chỉ cảm nhận được độ dốc dưới chân.

:::hoi doan-1 tay
Chiến thuật nào hợp lý nhất?
- [x] Bước một bước nhỏ theo hướng dốc xuống nhất, dừng lại dò, rồi bước tiếp :: Đó là toàn bộ gradient descent. Khó ở chữ "nhỏ": nhỏ bao nhiêu?
- [ ] Dò thật kỹ một lần ở chỗ đang đứng, rồi cứ thế chạy thẳng theo hướng đó tới khi hết dốc :: Dốc đổi hướng liên tục, bạn sẽ đâm vào sườn bên kia.
- [ ] Nhảy ngẫu nhiên, chỗ nào thấp hơn thì ở lại :: Với một tỉ chiều thì gần như không bao giờ nhảy trúng chỗ thấp hơn.
:::

:::hoi nhac-1 tay
Nhắc bài Gradient. Gradient tại chỗ đang đứng là (4, -2). Nên đi hướng nào?
- [ ] (4, -2) :: Đó là hướng lên dốc.
- [x] (-4, 2) :: Đổi dấu tất cả.
- [ ] (-2, 4) :: Đổi chỗ không phải là đổi dấu.
:::

# 2. Viên bi trên mặt loss
> Xuống núi trong sương mù, chỉ thấy được chỗ dưới chân.

Bạn đứng trên sườn núi, sương dày, muốn xuống thung lũng. Không thấy đường, nhưng bàn chân cảm được mặt đất đang nghiêng về phía nào. Vậy cứ bước một bước về phía dốc xuống, dừng lại dò, rồi bước tiếp.

Bước ngắn quá thì tối mịt mới tới. Bước dài quá thì nhảy qua luôn thung lũng, sang sườn bên kia, có khi còn cao hơn chỗ cũ.

Đổi sang máy học: **chỗ bạn đứng** là các trọng số hiện tại, **độ cao** là loss, **độ nghiêng dưới chân** là gradient, **độ dài bước** là learning rate. Mặt dưới đây vẽ đúng như vậy: mỗi điểm là một bộ trọng số, càng cao thì loss càng lớn.

Thử lần lượt: để mặc định rồi chạy. Kéo learning rate xuống 0,01. Bấm "Learning rate quá lớn". Rồi chọn "Hai cái hố" và đổi chỗ xuất phát.

:::khung MatLoss
:::

# 3. Một dòng công thức
> Phần còn lại là chọn một con số.

## Tính tay một lần

Lấy loss đơn giản nhất: $L = w^2$. Đáy ở $w = 0$, độ dốc tại mỗi chỗ là $2w$. Bắt đầu ở $w = 4$. Mỗi bước làm đúng một việc: **lấy chỗ đang đứng, trừ đi (độ dốc nhân với một con số tự chọn)**. Con số tự chọn đó là learning rate, viết là $\eta$ (đọc là "eta").

| Bước | $\eta = 0{,}1$ | $\eta = 0{,}9$ | $\eta = 1{,}1$ |
|---|---|---|---|
| 0 | 4 | 4 | 4 |
| 1 | 4 − 0,1 × 8 = 3,2 | 4 − 7,2 = −3,2 | 4 − 8,8 = −4,8 |
| 2 | 2,56 | 2,56 | 5,76 |
| 3 | 2,05 | −2,05 | −6,91 |
| | tiến êm | nhảy hai bên, vẫn vào | xa dần, **nổ** |

Cùng một bài toán, cùng một cách làm, chỉ khác một con số.

## Công thức

$$
w \leftarrow w - \eta \, \nabla L(w)
$$

Mũi tên $\leftarrow$ nghĩa là "gán lại", như dấu `=` trong Python. $\nabla L(w)$ là gradient của loss tại $w$, và $\eta$ là **learning rate**. Bước đi dài bằng $\eta \times$ độ dốc, nên gần đáy, dốc thoải, bước **tự** ngắn lại.

Với $L = a w^2$ thì mỗi bước là $w \leftarrow (1 - 2a\eta)\, w$. Nhìn số trong ngoặc:

- Nằm giữa 0 và 1: tiến dần về đáy, êm.
- Nằm giữa -1 và 0: nhảy qua nhảy lại hai bên đáy, vẫn vào.
- Nhỏ hơn -1: mỗi bước xa đáy hơn bước trước. **Nổ**.

Vậy ngưỡng an toàn là $\eta < 1/a$. Chỗ nào cong gắt (a lớn) thì phải đi bước nhỏ. Mà mô hình thật thì cong gắt theo hướng này, thoải theo hướng kia, một $\eta$ phải dùng chung. Đó là "thung lũng hẹp", và là lý do có Adam ở bài sau.

:::hoi vi-sao tay
Loss của bạn là `nan` sau 20 bước. Thử điều gì **đầu tiên**?
- [ ] Đổi sang mô hình lớn hơn :: Mô hình lớn cũng sẽ nổ y như vậy.
- [x] Giảm learning rate 10 lần :: Loss tăng vọt rồi thành `nan` là dấu hiệu kinh điển của bước quá dài.
- [ ] Train thêm :: `nan` rồi thì mọi bước sau đều là `nan`.
:::

## Nhìn đường loss mà đoán bệnh

- Giảm đều rồi phẳng: tốt.
- Giảm rất chậm, gần như thẳng ngang: learning rate quá nhỏ.
- Răng cưa mạnh: hơi lớn.
- Tăng vọt hoặc ra `nan`: quá lớn. Chia 10 rồi thử lại.

**Cực tiểu địa phương** là cái hố không phải sâu nhất. Nghe đáng sợ, nhưng trong không gian hàng triệu chiều, chỗ bị chặn ở **mọi** hướng rất hiếm. Hay gặp hơn là **điểm yên ngựa**: phẳng, đi hướng này thì lên, hướng khác thì xuống. Ở đó chỉ bị chậm lại chứ không kẹt.

# 4. Từng bước một
> Loss là x² + 4y², dốc theo y gấp bốn lần theo x.

:::thuat khoa=gradient-descent
## Đi xuống thung lũng
goi: xuong(w, lr)
nhap: w = [-4, 2] :: Chỗ xuất phát
nhap: lr = 0.1 :: Learning rate
mau: Quá nhỏ | lr=0.01
mau: Dao động | lr=0.23
mau: Nổ | lr=0.26
mau: Vừa đẹp | lr=0.18
kiem: len(w) == 2 and all(abs(x) <= 5 for x in w) and 0 < lr <= 1 :: Hai số từ -5 tới 5, learning rate từ 0 tới 1.
ve: diem [[*p, 0] for p in di] | doan=[[*di[k], *di[k + 1]] for k in range(len(di) - 1)] + vong | khung=[-5.5, 5.5, -3.2, 3.2] | sang=[len(di) - 1] | ten=Đường đi nhìn từ trên xuống, các vòng là chỗ có cùng loss
ve: duong {"loss": loss} | ten=Loss qua từng bước
bien: buoc, g
---
import math
#%%
vong = [[c * math.cos(t / 12 * math.pi), c / 2 * math.sin(t / 12 * math.pi), c * math.cos((t + 1) / 12 * math.pi), c / 2 * math.sin((t + 1) / 12 * math.pi)] for c in (1, 2.5, 4) for t in range(24)]
def xuong(w, lr):
    di, loss, g, buoc = [tuple(w)], [round(w[0] ** 2 + 4 * w[1] ** 2, 3)], None, 0
    for buoc in range(1, 16):  #= Lặp lại nhiều lần
        g = [round(2 * w[0], 3), round(8 * w[1], 3)]  #= Tính gradient tại chỗ đang đứng
        w = [round(w[0] - lr * g[0], 4), round(w[1] - lr * g[1], 4)]  #= Bước ngược hướng gradient, dài bằng lr nhân gradient
        di.append(tuple(w))
        loss.append(round(w[0] ** 2 + 4 * w[1] ** 2, 3))  #: Bước {buoc}: gradient {tuple(g)}, đi tới ({w[0]:.2f}, {w[1]:.2f}), loss {loss[-1]:.2f}.{" Loss tăng lên!" if loss[-1] > loss[-2] else ""}
        if loss[-1] < 0.01 or loss[-1] > 1000:  #= Dừng khi đã tới đáy, hoặc khi nổ
            break  #: {"Đã sát đáy." if loss[-1] < 1 else "Loss phình to. Dừng, giảm learning rate."}
    return w
:::

Ngưỡng nổ theo công thức: $a = 4$ thì $\eta$ phải dưới 0,25. Mẫu "Dao động" là 0,23, mẫu "Nổ" là 0,26.

# 5. Tự code: gradient descent
> Mười dòng này train được mọi thứ trong khóa học.

:::code gradient-descent
:::

# 6. Trong AI: chọn learning rate
> Thử theo cấp số nhân, không thử 0,1 rồi 0,2 rồi 0,3.

:::chay chon_lr.py
import numpy as np
r = np.random.default_rng(0)
X = np.c_[r.normal(size=(300, 5)), np.ones(300)]
y = X @ r.normal(size=6) + 0.2 * r.normal(size=300)  #: Trọng số thật được sinh ngẫu nhiên, máy phải tìm lại.
def train(lr, buoc=100):
    w = np.zeros(6)
    for _ in range(buoc):
        w -= lr * 2 / len(X) * X.T @ (X @ w - y)  #: Đúng một dòng công thức.
        if not np.isfinite(w).all() or abs(w).max() > 1e6:  #: Trọng số thành vô cực hoặc to bất thường: đã nổ, dừng luôn.
            return float("inf")
    return ((X @ w - y) ** 2).mean()
for lr in (1e-4, 1e-3, 1e-2, 1e-1, 0.3, 1.0, 3.0):  #: Mỗi lần gấp khoảng 10. Khoảng cần dò rất rộng nên nhảy từng bước nhỏ là phí công.
    L = train(lr)
    print(f"lr {lr:<7} loss sau 100 bước: {'nổ' if L == float('inf') else f'{L:.4f}'}")
cong = 2 / len(X) * np.linalg.eigvalsh(X.T @ X)  #: Trị riêng cho biết mặt loss cong tới đâu theo từng hướng chính.
print("cong nhất:", cong[-1].round(2), "→ ngưỡng nổ khoảng", (2 / cong[-1]).round(2))  #: Khớp với bảng trên: 0.3 chạy tốt, còn vượt ngưỡng thì nổ.
:::

Trị riêng lớn nhất cho biết hướng cong gắt nhất, nên nó quyết định ngưỡng nổ. Bài Trị riêng vừa có thêm một công dụng.

# 7. Lỗi hay gặp
> Loss đứng yên cũng có nhiều lý do.

:::hoi loi-1 tay
Loss giảm rất chậm và đều. Đồng nghiệp bảo "chắc tới đáy rồi". Kiểm tra thế nào?
- [ ] Tin đồng nghiệp, vì loss giảm chậm và đều là dấu hiệu quen thuộc của đáy :: Đứng yên và bò rất chậm nhìn giống hệt nhau trên đồ thị.
- [x] Xem độ dài gradient, và thử learning rate lớn gấp 3 tới 10 lần :: Gradient còn lớn mà loss giảm chậm là do bước quá nhỏ.
- [ ] Vẽ đồ thị to hơn :: Không cho thêm thông tin gì.
:::

:::hoi loi-2 tay
Đặc trưng thứ nhất có giá trị khoảng 1 000, đặc trưng thứ hai khoảng 0,01. Gradient descent sẽ thế nào?
- [ ] Bình thường, vì gradient descent tự chọn bước riêng cho từng đặc trưng nên đơn vị nào cũng như nhau :: Loss sẽ cong gấp hàng tỉ lần theo một hướng so với hướng kia.
- [x] Nổ theo hướng thứ nhất nếu bước lớn, đứng yên theo hướng thứ hai nếu bước nhỏ :: Không có learning rate nào vừa cả hai. Chuẩn hóa đặc trưng làm thung lũng tròn lại.
- [ ] Báo lỗi shape :: Shape không liên quan.
:::

# 8. Bài tập
> Bài cuối tự tìm độ dài bước.

:::baitap nguong-no gd-hoi-quy buoc-thich-nghi
:::

# 9. Kiểm tra
> Mở lại khung 3D, tự làm cho viên bi kẹt ở hố nông.

:::giaithich giai-thich
Learning rate quá nhỏ và quá lớn gây ra chuyện gì? Vì sao?
- Quá nhỏ thì mỗi bước đi được rất ít, tốn rất nhiều bước.
- Quá lớn thì nhảy qua đáy sang sườn bên kia, có thể cao hơn chỗ cũ.
- Mỗi lần như vậy gradient lại lớn hơn nên bước sau còn dài hơn, loss phình ra.
- Ngưỡng phụ thuộc vào chỗ cong gắt nhất của mặt loss.
:::

:::hoi kt-1 tay
`L = 5w²`. Learning rate nào chắc chắn nổ?
- [ ] 0,05 :: Hệ số là 1 - 2·5·0,05 = 0,5. Tiến êm về đáy.
- [ ] 0,15 :: Hệ số -0,5: nhảy qua nhảy lại nhưng vẫn vào.
- [x] 0,25 :: Hệ số 1 - 2,5 = -1,5. Mỗi bước xa gấp rưỡi.
:::
