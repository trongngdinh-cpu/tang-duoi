---
title: SGD, momentum, Adam và regularization
phase: 4
order: 17
summary: Gradient tính trên ít mẫu cho nhanh, cộng đà cho mượt, chỉnh bước riêng cho từng trọng số, và phạt trọng số lớn.
pattern: sửa cách bước, không sửa cách tính gradient
needs: [gradient-descent, ham-loss, lay-mau]
mainTask: adam
lab:
  id: toi-uu
  title: Ba cách đi trong thung lũng hẹp
  text: Gradient descent, momentum và Adam đi từ cùng một chỗ.
videos:
  - "Q81RR3yKn30 | Regularization Part 1, Ridge (L2) Regression | StatQuest with Josh Starmer | Cả video | Vì sao chấp nhận khớp kém hơn một chút trên dữ liệu train lại tốt hơn. | lambda rất lớn thì đường thẳng trông thế nào?"
sources:
  - "Adam, A Method for Stochastic Optimization | https://arxiv.org/abs/1412.6980 | Thuật toán 1, công thức và vì sao phải chỉnh lệch lúc đầu"
  - "Decoupled Weight Decay Regularization | https://arxiv.org/abs/1711.05101 | AdamW, vì sao tách weight decay ra khỏi gradient"
---

# 1. Một triệu mẫu cho một bước đi
> Mỗi bước gradient descent phải đọc hết dữ liệu.

:::hoi doan-1 tay
Có 1 triệu mẫu. Cách nào học nhanh hơn trong cùng một phút?
- [ ] Tính gradient chính xác trên cả triệu mẫu, bước một bước :: Rất chính xác, nhưng chỉ đi được vài bước.
- [x] Lấy ngẫu nhiên 64 mẫu, ước lượng gradient, bước luôn, rồi lấy 64 mẫu khác :: Hướng hơi lệch nhưng đi được hàng nghìn bước. Bài Lấy mẫu nói sai số chỉ giảm theo căn n: gấp 15 000 lần dữ liệu chỉ chính xác hơn 125 lần.
- [ ] Bỏ bớt, chỉ giữ 64 mẫu mãi mãi :: Mô hình sẽ học thuộc 64 mẫu đó.
:::

:::hoi nhac-1 tay
Nhắc bài Gradient descent. Vì sao thung lũng hẹp khó đi?
- [x] Hướng dốc đứng ép learning rate phải nhỏ, còn hướng thoải thì cần bước lớn :: Hôm nay có hai cách chữa: thêm đà, và cho mỗi hướng một bước riêng.
- [ ] Vì gradient bằng 0 :: Gradient vẫn khác 0.
- [ ] Vì thung lũng có rất nhiều đáy nhỏ nằm sát nhau, đi tới đâu cũng dễ bị kẹt lại :: Thung lũng hẹp chỉ có một đáy.
:::

# 2. Hòn bi nặng và đôi giày thông minh
> Hai ý tưởng, ghép lại thành Adam.

**Đà (momentum)**: thả một hòn bi nặng. Hai bên thành thung lũng đẩy qua đẩy lại thì triệt tiêu nhau, còn hướng dọc thung lũng thì cộng dồn. Bi đi nhanh dần đúng hướng cần đi.

**Giày thông minh**: hướng nào gần đây dốc gắt thì tự bước ngắn lại, hướng nào thoải thì bước dài ra. Mỗi trọng số có một learning rate riêng.

Đổi giữa ba cách trên mặt "Thung lũng hẹp" và "Yên ngựa":

:::khung MatLossCachDi
:::

# 3. Bốn dòng công thức
> $g$ là gradient trên một nhóm mẫu nhỏ (mini-batch).

## Tính tay một bước Adam

Adam nhớ hai con số cho **mỗi** trọng số: $m$ là hướng đi trung bình gần đây, $v$ là độ lớn trung bình (đã bình phương) gần đây. Mỗi bước, cả hai giữ lại phần lớn số cũ và pha thêm một ít từ gradient mới.

Trọng số $w = 1$, gradient $g = 0{,}5$, learning rate $\eta = 0{,}1$. Lúc đầu $m = v = 0$.

1. Pha 10% gradient vào $m$: $m = 0{,}1 \times 0{,}5 = 0{,}05$.
2. Pha 0,1% bình phương gradient vào $v$: $v = 0{,}001 \times 0{,}25 = 0{,}00025$.
3. Cả hai vừa bắt đầu từ 0 nên đang quá nhỏ. Chia lại cho đúng phần đã pha: $0{,}05 / 0{,}1 = 0{,}5$ và $0{,}00025/0{,}001 = 0{,}25$.
4. Bước đi: $0{,}1 \times 0{,}5 / \sqrt{0{,}25} = 0{,}1$. Vậy $w$ mới là 0,9.

Để ý: bước đầu tiên dài đúng bằng $\eta$, **dù gradient là bao nhiêu**. Gradient 0,0005 hay 500 cũng vậy, vì nó bị chia cho độ lớn của chính nó. Đó là lý do Adam ít kén learning rate hơn SGD.

## Công thức của cả ba

**SGD**: $w \leftarrow w - \eta g$.

**Momentum**: $v \leftarrow \beta v + g$, rồi $w \leftarrow w - \eta v$. Thường $\beta = 0{,}9$.

**Adam** là bốn bước vừa tính ở trên. $\beta_1 = 0{,}9$ và $\beta_2 = 0{,}999$ là phần số cũ được giữ lại, $t$ là số thứ tự của bước, $\epsilon$ là một số rất nhỏ để khỏi chia cho 0:

$$
m \leftarrow \beta_1 m + (1 - \beta_1) g \qquad v \leftarrow \beta_2 v + (1 - \beta_2) g^2
$$

$$
\hat m = \frac{m}{1 - \beta_1^t} \qquad \hat v = \frac{v}{1 - \beta_2^t} \qquad w \leftarrow w - \eta \frac{\hat m}{\sqrt{\hat v} + \epsilon}
$$

Vì sao chia cho $1 - \beta^t$? Vì $m$ và $v$ bắt đầu từ 0 nên lúc đầu bị kéo thấp. Ở bước 1, $m = 0{,}1g$, chia cho $0{,}1$ thì về đúng $g$.

**Regularization** là phạt trọng số lớn để mô hình đừng học thuộc nhiễu:

$$
L_{\text{mới}} = L + \lambda \|w\|_2^2 \;(\text{L2}) \qquad L + \lambda \|w\|_1 \;(\text{L1})
$$

L2 kéo mọi trọng số nhỏ lại. L1 đẩy nhiều trọng số về **đúng 0**, tức là tự chọn đặc trưng. **AdamW** tách phần phạt ra khỏi gradient, trừ thẳng $\eta \lambda w$, và là lựa chọn mặc định khi train LLM.

:::hoi vi-sao tay
Trong Adam, nhân mọi gradient lên 1 000 lần thì bước đi đổi thế nào?
- [ ] Dài gấp 1 000 :: Đó là SGD.
- [x] Gần như không đổi :: Tử gấp 1 000, mẫu cũng gấp 1 000. Bước dài cỡ η bất kể loss tính theo đơn vị nào. Vì vậy learning rate 1e-3 hay dùng được cho nhiều bài toán.
- [ ] Ngắn đi 1 000 lần :: Hai phần triệt tiêu nhau.
:::

## Mini-batch là gì, và vì sao

Tính gradient trên cả triệu mẫu thì chính xác nhưng mỗi bước mất rất lâu. Tính trên 64 mẫu thì hơi nhiễu nhưng nhanh gấp vạn lần, và đi được vạn bước trong cùng thời gian. Chút nhiễu còn giúp bật ra khỏi các hố nông.

- **Batch**: nhóm mẫu dùng cho một bước.
- **Bước** (*step*): một lần sửa trọng số.
- **Epoch**: đi hết toàn bộ dữ liệu một lượt. 1 600 mẫu, batch 64 thì một epoch là 25 bước.

# 4. Ba cách đi cạnh nhau
> Cùng chỗ xuất phát, cùng số bước, trên mặt loss 0,1x² + 2y².

:::thuat khoa=adam
## So ba cách
goi: so(w, lr_sgd, lr_adam)
nhap: w = [-4, 1.5] :: Chỗ xuất phát
nhap: lr_sgd = 0.2 :: Learning rate của SGD và momentum
nhap: lr_adam = 0.5 :: Learning rate của Adam
mau: SGD gần ngưỡng nổ | lr_sgd=0.48
mau: Adam bước nhỏ | lr_adam=0.1
kiem: len(w) == 2 and all(abs(x) <= 5 for x in w) and 0 < lr_sgd <= 0.6 and 0 < lr_adam <= 1 :: Tọa độ từ -5 tới 5, learning rate SGD tới 0,6, Adam tới 1.
ve: diem [[*p, ten] for ten, ds in duong.items() for p in ds] | khung=[-5.5, 2.5, -2.5, 2.5] | ten=Đáy ở (0, 0)
ve: duong {ten: [f(p) for p in ds] for ten, ds in duong.items()} | ten=Loss qua từng bước
bien: t
---
def f(p):
    return round(0.1 * p[0] ** 2 + 2 * p[1] ** 2, 3)
#%%
def so(w, lr_sgd, lr_adam):
    grad = lambda p: (0.2 * p[0], 4 * p[1])
    duong = {"SGD": [tuple(w)], "đà": [tuple(w)], "Adam": [tuple(w)]}
    v, m, s, t = [0, 0], [0, 0], [0, 0], 0
    for t in range(1, 21):  #= Lặp lại
        p = duong["SGD"][-1]
        duong["SGD"].append(tuple(x - lr_sgd * g for x, g in zip(p, grad(p))))  #= SGD: ngược gradient
        p = duong["đà"][-1]
        v = [0.8 * a + g for a, g in zip(v, grad(p))]
        duong["đà"].append(tuple(x - lr_sgd * a for x, a in zip(p, v)))  #= Đà: ngược tổng tích lũy của gradient
        p = duong["Adam"][-1]
        g = grad(p)
        m = [0.9 * a + 0.1 * b for a, b in zip(m, g)]
        s = [0.999 * a + 0.001 * b * b for a, b in zip(s, g)]
        duong["Adam"].append(tuple(x - lr_adam * (a / (1 - 0.9 ** t)) / ((b / (1 - 0.999 ** t)) ** 0.5 + 1e-8) for x, a, b in zip(p, m, s)))  #= Adam: đà chia cho độ gắt gần đây  #: Bước {t}: loss SGD {f(duong["SGD"][-1])}, đà {f(duong["đà"][-1])}, Adam {f(duong["Adam"][-1])}.
    return duong
:::

# 5. Tự code: Adam
> Thuật toán đã train gần như mọi mô hình lớn.

:::code adam
:::

# 6. Trong AI: vòng lặp train hoàn chỉnh
> Mini-batch, xáo dữ liệu, warmup rồi giảm dần learning rate.

:::chay vong_train.py
import math
import numpy as np
r = np.random.default_rng(0)
X = np.c_[r.normal(size=(2000, 20)), np.ones(2000)]  #: 2000 mẫu, 20 đặc trưng, thêm cột 1 cho độ lệch.
that = np.r_[r.normal(size=5) * 2, np.zeros(15), 1.0]  #: Chỉ 5 đặc trưng đầu có ích, 15 cái còn lại là nhiễu.
y = X @ that + 0.5 * r.normal(size=2000)
Xt, yt, Xv, yv = X[:1600], y[:1600], X[1600:], y[1600:]  #: Giữ riêng 400 mẫu để kiểm tra, không bao giờ dùng để train.
B, so_epoch = 64, 8
tong = so_epoch * (1600 // B)  #: Tổng số bước, cần cho lịch learning rate.
def lich(t):
    if t < 20:  #: **Warmup**: 20 bước đầu tăng dần từ 0. Lúc mới bắt đầu gradient còn hỗn loạn, đi mạnh ngay dễ hỏng.
        return 0.05 * t / 20
    tien_do = (t - 20) / (tong - 20)
    return 0.05 * 0.5 * (1 + math.cos(math.pi * tien_do))  #: Rồi giảm dần theo hình cosin về 0, để cuối cùng đáp xuống nhẹ nhàng.
w, m, v, t = np.zeros(21), 0, 0, 0
for epoch in range(so_epoch):
    thu_tu = r.permutation(1600)  #: Xáo lại mỗi epoch, để các batch lần nào cũng khác.
    for k in range(0, 1600, B):
        i = thu_tu[k:k + B]
        t += 1
        g = 2 / len(i) * Xt[i].T @ (Xt[i] @ w - yt[i])  #: Gradient chỉ tính trên một batch.
        m = 0.9 * m + 0.1 * g  #: Trung bình động của gradient: phần **đà**.
        v = 0.999 * v + 0.001 * g * g  #: Trung bình động của bình phương: độ **gắt** của từng hướng.
        m_dung = m / (1 - 0.9 ** t)  #: Sửa lệch do bắt đầu từ 0.
        v_dung = v / (1 - 0.999 ** t)
        w = w - lich(t) * (m_dung / (np.sqrt(v_dung) + 1e-8) + 0.01 * w)  #: Bước của AdamW. Phần `0.01 * w` kéo mọi trọng số về gần 0 một chút.
    if epoch % 2 == 1:
        loss_t = ((Xt @ w - yt) ** 2).mean()
        loss_v = ((Xv @ w - yv) ** 2).mean()  #: Loss trên dữ liệu chưa từng thấy. Đây mới là con số đáng tin.
        print(f"epoch {epoch + 1}: train {loss_t:.3f}, val {loss_v:.3f}, lr {lich(t):.4f}")
print("nhiễu không thể khử là 0.25, nên loss quanh đó là hết cỡ")  #: Nhiễu có độ lệch 0.5 nên phương sai là 0.25. Không model nào xuống thấp hơn được.
:::

# 7. Lỗi hay gặp
> Mini-batch cần xáo, và lần chạy lại cần nhớ đủ thứ.

:::hoi loi-1 tay
Dữ liệu xếp sẵn theo lớp, train không xáo. Loss nhấp nhô theo chu kỳ. Vì sao?
- [ ] Learning rate quá nhỏ, nên loss cứ lên xuống quanh một chỗ mà không đi tiếp được :: Nhỏ thì loss phẳng lì, không nhấp nhô theo chu kỳ.
- [x] Mỗi batch chỉ có một lớp, mô hình bị kéo hết về lớp này rồi lớp khác :: Gradient của batch phải là ước lượng của gradient toàn bộ. Muốn vậy batch phải được lấy ngẫu nhiên.
- [ ] Adam bị lỗi :: SGD cũng gặp y như vậy.
:::

:::hoi loi-2 tay
Lưu trọng số rồi hôm sau train tiếp bằng Adam. Loss vọt lên lúc đầu. Quên gì?
- [ ] Quên lưu learning rate :: Có thể là một phần, nhưng còn thứ lớn hơn.
- [x] Quên lưu m, v và t của optimizer :: Adam mất trí nhớ về độ gắt của từng trọng số nên bước lung tung. Checkpoint phải có cả trạng thái optimizer.
- [ ] Quên xáo dữ liệu :: Không làm loss vọt lên ngay.
:::

# 8. Bài tập
> Bài cuối cho thấy vì sao L1 tạo ra số 0.

:::baitap xao-batch lich-lr lasso
:::

# 9. Kiểm tra
> Nói bằng hòn bi và đôi giày.

:::giaithich giai-thich
Adam khác SGD ở hai điểm nào, và mỗi điểm chữa vấn đề gì?
- Nó dùng trung bình động của gradient, tức là có đà, nên bớt rung và đi nhanh theo hướng ổn định.
- Nó chia cho căn trung bình động của gradient bình phương, nên mỗi trọng số có bước riêng.
- Điểm thứ hai giúp thung lũng hẹp: hướng gắt bước ngắn, hướng thoải bước dài.
- Phải chỉnh lệch lúc đầu vì hai trung bình bắt đầu từ 0.
:::

:::hoi kt-1 tay
Muốn mô hình tuyến tính tự bỏ các đặc trưng vô ích, chọn loại phạt nào?
- [ ] L2 :: Nó làm trọng số nhỏ đi nhưng hiếm khi bằng đúng 0.
- [x] L1 :: Lực kéo về 0 không yếu đi khi trọng số nhỏ dần, nên kéo được tới đúng 0.
- [ ] Giảm learning rate :: Đó không phải là phạt.
:::
