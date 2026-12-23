---
title: Chain rule và đồ thị tính toán
phase: 4
order: 10
summary: Hàm lồng trong hàm thì nhân các đạo hàm lại. Đi ngược đồ thị một lần là có mọi đạo hàm. Đó là backprop.
pattern: đi ngược và cộng dồn
needs: [gradient, topo-sort]
mainTask: lan-nguoc
lab:
  id: chain-rule
  title: Đi ngược đồ thị tính toán
  text: Tính xuôi một lần, rồi truyền đạo hàm ngược về từng đầu vào.
videos:
  - "YG15m2VwSjA | Visualizing the chain rule and product rule - Chapter 4, Essence of calculus | 3Blue1Brown | Cả video | Nhìn thấy một cái nhích truyền qua từng hàm. | Vì sao các đạo hàm được nhân với nhau chứ không phải cộng?"
sources:
  - "Mathematics for Machine Learning | https://mml-book.github.io/ | Chương 5.6, backpropagation và automatic differentiation"
  - "Automatic Differentiation in Machine Learning, a Survey | https://arxiv.org/abs/1502.05767 | So sánh nhích, đạo hàm bằng tay, đi xuôi và đi ngược"
---

# 1. Bánh răng
> Quay bánh thứ nhất 1 vòng thì bánh thứ hai quay 3 vòng.

:::hoi doan-1 tay
Bánh thứ hai quay 1 vòng thì bánh thứ ba quay 2 vòng. Quay bánh thứ nhất 1 vòng thì bánh thứ ba quay mấy vòng?
- [ ] 5 :: Đó là cộng. Mỗi vòng của bánh hai làm bánh ba quay 2 vòng, mà bánh hai quay tới 3 vòng.
- [x] 6 :: 3 × 2. Các tỉ lệ nối tiếp nhau thì nhân lại. Đạo hàm cũng là tỉ lệ, nên cũng nhân lại.
- [ ] 2 :: Đó là tỉ lệ của riêng bánh hai và ba.
:::

:::hoi nhac-1 tay
Nhắc bài Topological sort. Thứ tự topo đảm bảo điều gì?
- [x] Việc nào cũng đứng sau mọi việc nó cần :: Tính xuôi theo thứ tự topo, tính đạo hàm theo thứ tự ngược lại.
- [ ] Việc ngắn làm trước :: Đó là chuyện lập lịch.
- [ ] Các việc xếp theo bảng chữ cái :: Không liên quan.
:::

# 2. Truy tìm trách nhiệm
> Món bánh bị mặn. Ai chịu trách nhiệm bao nhiêu?

Bánh mặn vì nhân mặn. Nhân mặn vì nước sốt. Nước sốt mặn vì muối. Muốn biết "bớt 1 gam muối thì bánh bớt mặn bao nhiêu", ta đi **ngược** từ cái bánh, nhân các mức ảnh hưởng trên đường đi.

Nếu muối còn vào bánh bằng một đường khác (vỏ bánh) thì **cộng** phần ảnh hưởng của cả hai đường.

Nhân dọc theo đường, cộng giữa các đường. Hết bài.

# 3. Hai câu, một thuật toán
> Câu thứ hai hay bị quên.

## Tính tay một lần

Một mô hình bé xíu: lấy $x$ nhân $w$, cộng $b$, so với đáp án $y$ rồi bình phương phần lệch. Tức là $L = (w x + b - y)^2$. Cho $w = 2$, $x = 3$, $b = 1$, $y = 5$. Câu hỏi: nhích $w$ thì $L$ đổi bao nhiêu?

**Đi xuôi**, tách ra từng phép nhỏ, mỗi phép một tên:

| Nút | Phép | Giá trị |
|---|---|---|
| $u$ | $w \cdot x$ | 6 |
| $v$ | $u + b$ | 7 |
| $e$ | $v - y$ | 2 |
| $L$ | $e^2$ | 4 |

**Đi ngược**, từ $L$ về. Ở mỗi nút chỉ hỏi một câu dễ: "nút này nhích một chút thì nút ngay sau nó đổi mấy lần?", rồi nhân với con số đã có ở nút sau.

| Đạo hàm | Cách tính | Kết quả |
|---|---|---|
| $dL/de$ | đạo hàm của $e^2$ là $2e$ | 4 |
| $dL/dv$ | $4 \times 1$ (trừ thì chuyển nguyên) | 4 |
| $dL/db$ | $4 \times 1$ (cộng thì chuyển nguyên) | 4 |
| $dL/du$ | $4 \times 1$ | 4 |
| $dL/dw$ | $4 \times x = 4 \times 3$ (nhân thì đổi chéo) | **12** |

**Thử lại:** tăng $w$ thêm 0,001 thì $v = 7{,}003$, $e = 2{,}003$, $L = 4{,}012$. Tăng 0,012, đúng bằng $12 \times 0{,}001$.

## Hai luật vừa dùng

**Nối tiếp thì nhân.** Nếu $y = f(u)$ và $u = g(x)$:

$$
\frac{dy}{dx} = \frac{dy}{du} \cdot \frac{du}{dx}
$$

**Nhiều đường thì cộng.** Nếu $x$ ảnh hưởng tới $y$ qua cả $u$ và $v$:

$$
\frac{dy}{dx} = \frac{dy}{du}\frac{du}{dx} + \frac{dy}{dv}\frac{dv}{dx}
$$

Mọi công thức, kể cả một LLM, viết được thành **đồ thị tính toán**: mỗi nút là một phép nhỏ như cộng, nhân, exp. Mỗi phép nhỏ có đạo hàm riêng rất dễ. Phần còn lại là ghép chúng.

- **Đi xuôi (forward)**: tính giá trị từng nút.
- **Đi ngược (backward)**: bắt đầu với $dL/dL = 1$, mỗi nút lấy đạo hàm của mình nhân với đạo hàm của phép nhỏ rồi **cộng dồn** vào các nút phía trước.

:::hoi vi-sao tay
Vì sao đi ngược từ loss, không đi xuôi từ từng trọng số?
- [ ] Vì đi xuôi cho kết quả sai :: Đi xuôi vẫn đúng, bài Đạo hàm đã làm với số đôi.
- [x] Vì loss chỉ có một, còn trọng số thì hàng tỉ :: Đi ngược một lần ra đạo hàm theo mọi trọng số. Đi xuôi thì mỗi trọng số phải đi một lần.
- [ ] Vì đi ngược không phải giữ lại các giá trị trung gian nên tốn ít bộ nhớ hơn :: Ngược lại, đi ngược phải giữ mọi giá trị trung gian. Đây là lý do train tốn RAM hơn chạy.
:::

Vì sao đi ngược chứ không đi xuôi? Vì có rất nhiều trọng số mà chỉ có **một** loss. Đi ngược một lượt là có đạo hàm theo **mọi** trọng số. Đi xuôi thì phải làm lại từ đầu cho từng trọng số.

# 4. Xuôi một lượt, ngược một lượt
> L = (w·x + b - y)². Theo dõi số ở dưới mỗi nút.

:::thuat
## Đi ngược đồ thị
goi: chay(w, x, b, y)
nhap: w = 2 :: w
nhap: x = 3 :: x
nhap: b = 1 :: b
nhap: y = 5 :: y
mau: Đoán đúng rồi | w=2 | x=2 | b=1
mau: x âm | w=1 | x=-2 | b=0 | y=1
kiem: all(abs(t) <= 9 for t in (w, x, b, y)) :: Các số từ -9 tới 9.
ve: dt {"w": ["w·x"], "x": ["w·x"], "w·x": ["+b"], "b": ["+b"], "+b": ["−y"], "y": ["−y"], "−y": ["L"], "L": []} | dang=nut | da=list(d) | cho=[k for k in gt if k not in d] | nhan={k: (f"{gt[k]:g}" if k in gt else "") + (f" ∂{d[k]:g}" if k in d else "") for k in ["w", "x", "w·x", "b", "+b", "y", "−y", "L"]} | vt={"w": (0, 0), "x": (0, 1.4), "w·x": (1.1, 0.5), "b": (1.1, 1.7), "+b": (2.2, 0.8), "y": (2.2, 1.9), "−y": (3.3, 1.1), "L": (4.3, 1.1)} | ten=Dưới mỗi nút: giá trị, và ∂ là đạo hàm của L theo nút đó
bien: nut
---
#%%
def chay(w, x, b, y):
    gt, d, nut = {"w": w, "x": x, "b": b, "y": y}, {}, None
    nut = "w·x"  #= Đi xuôi: tính từng nút
    gt[nut] = w * x  #: Đi xuôi: w·x = {gt[nut]}.
    nut = "+b"
    gt[nut] = gt["w·x"] + b  #: Cộng b được {gt[nut]}.
    nut = "−y"
    gt[nut] = gt["+b"] - y  #: Trừ y được sai số e = {gt[nut]}.
    nut = "L"
    gt[nut] = gt["−y"] ** 2  #: Bình phương: L = {gt[nut]}. Xong lượt đi.
    d["L"] = 1  #= Đi ngược: bắt đầu từ L với số 1  #: Đi ngược. Đạo hàm của L theo chính nó là 1.
    nut = "−y"
    d[nut] = d["L"] * 2 * gt["−y"]  #= Bình phương: nhân với 2e  #: Đạo hàm của e² là 2e = {2 * gt["−y"]}, nhân với 1.
    nut = "+b"
    d["+b"], d["y"] = d["−y"], -d["−y"]  #= Trừ: bên trái giữ nguyên, bên phải đổi dấu  #: Phép trừ: nút bên trái nhận nguyên {d["−y"]}, y nhận {d["y"]}.
    nut = "w·x"
    d["w·x"] = d["b"] = d["+b"]  #= Cộng: chia nguyên cho cả hai bên  #: Phép cộng chuyển nguyên {d["+b"]} cho cả hai nhánh.
    nut = "w"
    d["w"] = d["w·x"] * x  #= Nhân: mỗi bên nhận số của bên kia  #: Phép nhân: w nhận {d["w·x"]} × x = {d["w"]}.  #? w nhận được bao nhiêu? | {d["w·x"] * x} | {d["w·x"] * w + 1} | {d["w·x"] + x + 2}
    nut = "x"
    d["x"] = d["w·x"] * w  #: x nhận {d["w·x"]} × w = {d["x"]}. Một lượt ngược, đủ mọi đạo hàm.
    return d
:::

Ba quy tắc nhớ nhanh: **cộng thì chia nguyên, nhân thì đổi chéo, max thì chỉ bên thắng được nhận**.

# 5. Tự code: đi ngược một đồ thị
> Đây là trái tim của PyTorch, thu gọn còn khoảng hai chục dòng.

:::code lan-nguoc
:::

# 6. Trong AI: backprop của logistic regression
> Mỗi dòng xuôi có một dòng ngược tương ứng.

:::chay backprop_logistic.py
import numpy as np
r = np.random.default_rng(0)
X = r.normal(size=(200, 2))  #: 200 điểm trên mặt phẳng.
y = (X[:, 0] - 2 * X[:, 1] > 0.3).astype(float)  #: Nhãn 0 hoặc 1, tùy điểm nằm phía nào của một đường thẳng.
w, b = np.zeros(2), 0.0
be = 1e-12  #: Số rất nhỏ, thêm vào để không bao giờ lấy log của 0 hoặc chia cho 0.
for buoc in range(301):
    z = X @ w + b  #: **Xuôi 1.** Điểm số của từng mẫu.
    p = 1 / (1 + np.exp(-z))  #: **Xuôi 2.** Sigmoid đổi điểm số thành xác suất.
    L = -(y * np.log(p + be) + (1 - y) * np.log(1 - p + be)).mean()  #: **Xuôi 3.** Cross-entropy. Nhãn là 1 thì chỉ còn vế đầu, nhãn là 0 thì chỉ còn vế sau.
    dp = -(y / (p + be) - (1 - y) / (1 - p + be)) / len(y)  #: **Ngược 3.** Đạo hàm của log là 1 chia. Chia `len(y)` vì loss lấy trung bình.
    dz = dp * p * (1 - p)  #: **Ngược 2.** Nhân với đạo hàm của sigmoid.
    dw = X.T @ dz  #: **Ngược 1.** Nhân thì đổi chéo, nên nhận `X`. Mỗi trọng số cộng dồn từ mọi mẫu.
    db = dz.sum()  #: Cộng thì chuyển nguyên, cộng dồn từ mọi mẫu.
    w -= 2.0 * dw
    b -= 2.0 * db
    if buoc % 100 == 0:
        print(f"bước {buoc:3}: loss {L:.3f}, đúng {((p > 0.5) == y).mean():.0%}")
print("dz rút gọn thành (p - y)/n:", np.allclose(dz, (p - y) / len(y)))  #: Hai dòng ngược 3 và ngược 2 gộp lại còn đúng một phép trừ. Code thật luôn viết dạng gọn này, vừa nhanh vừa không cần `be`.
:::

Dòng cuối là một món quà của toán: sigmoid gặp cross-entropy thì mọi thứ rút gọn còn $p - y$, sai bao nhiêu thì sửa bấy nhiêu.

# 7. Lỗi hay gặp
> Một dấu cộng bị thiếu.

:::hoi loi-1 tay
Tính đạo hàm của `y = x * x` bằng đồ thị. Nút nhân có hai đầu vào, cả hai đều là x. Gán `d[x] = ...` thay vì `d[x] += ...` thì ra gì?
- [ ] 2x, vẫn đúng :: Lần gán thứ hai đè lên lần thứ nhất.
- [x] x, thiếu mất một nửa :: Có hai đường từ x tới y nên phải cộng cả hai. Đây là lỗi số một khi tự viết backprop.
- [ ] 0 :: Mỗi lần gán đều khác 0.
:::

:::hoi loi-2 tay
Vòng lặp train trong PyTorch quên gọi `optimizer.zero_grad()`. Chuyện gì xảy ra?
- [ ] PyTorch báo lỗi ở bước thứ hai vì gradient đã có giá trị :: Không có lỗi nào.
- [x] Gradient của các bước cũ cộng dồn vào bước mới :: PyTorch luôn `+=`, đúng vì lý do ở câu trên. Nên mỗi vòng phải tự xóa về 0.
- [ ] Gradient bằng 0 mãi :: Ngược lại, nó phình to dần.
:::

# 8. Bài tập
> Bài cuối sẽ được mở rộng thành cả một thư viện ở Phase 6.

:::baitap nhan-doc-duong ba-quy-tac dao-ham-bieu-thuc
:::

# 9. Kiểm tra
> Vẽ đồ thị của (a + b)·b rồi tự đi ngược.

:::giaithich giai-thich
Backprop là gì? Vì sao nó tính được đạo hàm theo hàng tỉ trọng số chỉ với một lượt đi ngược?
- Mọi phép tính được chia thành đồ thị các phép nhỏ.
- Đi xuôi tính và giữ lại giá trị từng nút.
- Đi ngược từ loss, mỗi nút nhân đạo hàm nhận được với đạo hàm của phép nhỏ rồi cộng vào nút phía trước.
- Mỗi cạnh chỉ đi qua một lần, phần chung không phải tính lại.
:::

:::hoi kt-1 tay
`y = (a + b)·b` tại a = 2, b = 3. dy/db bằng bao nhiêu?
- [ ] 5 :: Đó mới là phần đi qua thừa số thứ hai.
- [x] 8 :: Hai đường: qua phép cộng được 3, qua thừa số b được 5. Cộng lại 8.
- [ ] 3 :: Đó mới là phần đi qua phép cộng. Cũng chính là dy/da.
:::
