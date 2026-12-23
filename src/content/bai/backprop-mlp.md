---
title: Backpropagation, tự tay train một mạng
phase: 6
order: 3
summary: Đi ngược qua từng lớp bằng NumPy. Hết bài này bạn có một mạng neural đọc chữ số do chính bạn viết.
pattern: mỗi dòng xuôi có một dòng ngược
needs: [mlp-forward, chain-rule, toi-uu]
mainTask: mang-tu-viet
lab:
  id: backprop-mlp
  title: Một bước học của mạng hai lớp
  text: Đi xuôi, tính loss, đi ngược, chỉnh trọng số. Xem từng con số đổi.
videos:
  - "Ilg3gGewQ5U | Backpropagation, intuitively - Deep Learning Chapter 3 | 3Blue1Brown | Cả video | Mỗi mẫu muốn chỉnh trọng số ra sao, trước khi có công thức. | Vì sao lấy trung bình mong muốn của nhiều mẫu?"
  - "q8SA3rM6ckI | Building makemore Part 4 - Becoming a Backprop Ninja | Andrej Karpathy | Xem sau khi nộp bài 5, từng đoạn một | Tự viết gradient cho từng phép tính rồi so với PyTorch. | Vì sao gradient của phép broadcasting phải cộng dồn?"
sources:
  - "Learning representations by back-propagating errors | https://www.nature.com/articles/323533a0 | Bài báo năm 1986 làm backprop nổi tiếng"
  - "Neural Networks and Deep Learning | http://neuralnetworksanddeeplearning.com/chap2.html | Chương 2, bốn phương trình của backprop"
---

# 1. Ai làm hỏng bữa tiệc
> 100 nghìn trọng số cùng góp vào một câu trả lời sai.

:::hoi doan-1 tay
Muốn biết mỗi trọng số chịu trách nhiệm bao nhiêu, cần bao nhiêu lượt tính qua mạng?
- [ ] 100 nghìn lượt, nhích từng trọng số :: Đúng nhưng quá chậm.
- [x] Khoảng 2 lượt: một xuôi, một ngược :: Phần chung của các đường đi chỉ tính một lần. Đây là lý do deep learning khả thi.
- [ ] 1 lượt :: Lượt xuôi mới chỉ cho biết câu trả lời sai.
:::

:::hoi nhac-1 tay
Nhắc bài Chain rule. `C = A @ B`, gradient nhận về là `G` (cùng shape với C). Gradient cho A là gì?
- [ ] G @ B :: Shape không khớp.
- [x] G @ B.T :: Shape dẫn đường: (n, m) @ (m, k) = (n, k), đúng shape của A.
- [ ] A.T @ G :: Đó là gradient cho B.
:::

# 2. Trả hàng ngược dây chuyền
> Khách trả lại món bánh vì mặn. Quản lý đi ngược từng trạm.

"Trạm cuối, anh góp bao nhiêu vào vị mặn này?" Trạm cuối tính phần của mình, rồi nói với trạm trước: "phần còn lại là do nguyên liệu anh đưa". Mỗi trạm chỉ cần biết **việc của mình** và **lời phàn nàn từ trạm sau**. Không trạm nào cần hiểu cả nhà máy.

# 3. Bốn dòng đi ngược
> Mạng hai lớp, ReLU ở giữa, softmax và cross-entropy ở cuối.

## Ý chính, nói bằng lời

Muốn biết phải chỉnh mỗi trọng số bao nhiêu, ta cần trả lời: *tăng trọng số này một chút thì loss đổi bao nhiêu?* Có 100 000 trọng số mà thử từng cái thì phải chạy mạng 100 000 lần. **Backpropagation** tính hết trong **một** lượt đi ngược.

Mẹo nằm ở chữ $\delta$ (đọc là "delta"). Mỗi lớp nhận từ lớp sau một tờ giấy ghi: "đầu ra của anh đổi một chút thì loss đổi chừng này". Từ tờ giấy đó, lớp làm hai việc:

1. Tính gradient cho trọng số **của mình**: lấy đầu vào nhân với $\delta$.
2. Viết tờ giấy mới cho lớp **trước**: lấy $\delta$ nhân với trọng số của mình.

## Tính tay một lần

Mạng một đường: $x = 2$, $w_1 = 3$, ReLU, $w_2 = 0{,}5$, đáp án $y = 1$, loss $= (\hat y - y)^2$.

Xuôi: $z = 6$, $h = 6$, $\hat y = 3$, loss = 4.

Ngược:
- $\delta$ ở đầu ra: $2(\hat y - y) = 4$
- Gradient của $w_2$: $h \times 4 = 24$
- $\delta$ ở lớp giữa: $4 \times w_2 = 2$, nhân tiếp 1 vì ReLU đang mở, vẫn là 2
- Gradient của $w_1$: $x \times 2 = 4$

Kiểm lại $w_1$: tăng lên 3,001 thì $\hat y = 3{,}001$, loss = 4,004001. Tăng 0,004 khi $w_1$ tăng 0,001, đúng là gấp 4.


Xuôi:

$$
z_1 = x W_1 + b_1 \qquad h = \text{ReLU}(z_1) \qquad z_2 = h W_2 + b_2 \qquad p = \text{softmax}(z_2)
$$

Ngược, mỗi dòng ứng với một dòng trên:

$$
\delta_2 = \frac{p - y}{n} \qquad \nabla W_2 = h^\top \delta_2 \qquad \delta_1 = (\delta_2 W_2^\top) \odot [z_1 > 0] \qquad \nabla W_1 = x^\top \delta_1
$$

$\delta$ (đọc là "delta") là gradient của loss theo $z$, tức là theo tổng trước khi qua hàm kích hoạt. $\nabla W$ là gradient theo $W$, $n$ là số mẫu, chữ $\top$ là xoay hàng thành cột. $[z_1 > 0]$ là bảng gồm 1 ở ô dương và 0 ở ô còn lại. $\odot$ là nhân từng ô. Gradient cho độ lệch là tổng $\delta$ theo các mẫu.

Hai điều phải nhớ:

1. **Gradient cùng shape với thứ nó chỉnh.** Viết xong thì `assert dW.shape == W.shape`.
2. Broadcasting lúc xuôi thành **cộng dồn** lúc ngược. $b$ được dùng cho $n$ mẫu, nên gradient của nó là tổng $n$ dòng.

Lượt ngược cần $h$, $z_1$, $x$ của lượt xuôi. Phải giữ chúng trong bộ nhớ, đó là vì sao train tốn RAM hơn nhiều so với chạy.

:::hoi vi-sao tay
Khởi tạo mọi trọng số bằng 0 thì sao?
- [ ] Vẫn học được bình thường, chỉ chậm hơn một chút ở vài bước đầu cho tới khi các trọng số tách xa nhau ra :: Các neuron sẽ không bao giờ khác nhau.
- [x] Mọi neuron trong một lớp tính giống hệt nhau, nhận gradient giống hệt nhau, mãi mãi là bản sao :: Với ReLU thì tệ hơn, gradient bằng 0 hết. Phải khởi tạo ngẫu nhiên để phá đối xứng.
- [ ] Học nhanh hơn :: Không học được gì.
:::

# 4. Một bước học, từng con số
> Một mẫu, 2 đầu vào, 2 neuron giữa, 1 đầu ra, loss là (đoán - y)².

:::thuat
## Xuôi, ngược, chỉnh
goi: hoc(x, y, lr)
nhap: x = [1, 2] :: Đầu vào
nhap: y = 3 :: Đáp án
nhap: lr = 0.05 :: Learning rate
mau: Bước quá dài | lr=0.4
mau: Một neuron đang tắt | x=[2, -1]
kiem: len(x) == 2 and max(map(abs, x)) <= 3 and abs(y) <= 9 and 0 < lr <= 1 :: Hai đầu vào tới 3, đáp án tới 9, learning rate tới 1.
ve: bang [[f"{v:.2f}" for v in h] for h in W1] | hang=["x1", "x2"] | cot=["h1", "h2"] | ten=W1
ve: bang [[f"{v:.2f}" for v in w2]] | hang=["h"] | cot=["h1", "h2"] | ten=w2
ve: tu so | ten=Các số giữ lại từ lượt xuôi và gradient của lượt ngược
ve: duong {"loss": loss_qua} | ten=Loss sau từng bước học
bien: buoc, du_doan
---
#%%
def hoc(x, y, lr):
    W1, w2 = [[0.5, -0.4], [0.3, 0.6]], [0.7, 0.5]
    so, loss_qua, du_doan, buoc = {}, [], None, 0
    for buoc in range(1, 5):  #= Lặp lại từng bước học
        so = {}
        z = [round(x[0] * W1[0][k] + x[1] * W1[1][k], 3) for k in (0, 1)]
        h = [max(0, v) for v in z]
        so["z"], so["h"] = list(z), list(h)  #= Xuôi: lớp giữa  #: Bước {buoc}, xuôi: z = {z}, qua ReLU được h = {h}.
        du_doan = round(h[0] * w2[0] + h[1] * w2[1], 3)
        loss_qua.append(round((du_doan - y) ** 2, 3))  #= Xuôi: đầu ra và loss  #: Đoán {du_doan}, đáp án {y}, loss {loss_qua[-1]}.
        d2 = round(2 * (du_doan - y), 3)
        so["δ2"] = d2  #= Ngược: loss theo đầu ra  #: Ngược: loss theo đầu ra là 2·({du_doan} - {y}) = {d2}.
        gw2 = [round(d2 * v, 3) for v in h]
        so["∇w2"] = list(gw2)  #= Ngược: trọng số lớp sau nhận δ nhân h  #: Gradient của w2 là δ2 nhân từng h: {gw2}.
        d1 = [round(d2 * w2[k], 3) if z[k] > 0 else 0 for k in (0, 1)]
        so["δ1"] = list(d1)  #= Ngược: truyền δ qua w2, neuron nào tắt thì chặn lại  #: Truyền về lớp giữa: {d1}.{" Neuron có z âm bị ReLU chặn, nhận 0." if 0 in d1 else ""}
        gW1 = [[round(d1[k] * v, 3) for k in (0, 1)] for v in x]
        so["∇W1"] = [str(g) for g in gW1]  #= Ngược: trọng số lớp đầu nhận δ nhân x  #: Gradient của W1: {gW1}.
        w2 = [round(w - lr * g, 4) for w, g in zip(w2, gw2)]
        W1 = [[round(w - lr * g, 4) for w, g in zip(a, b)] for a, b in zip(W1, gW1)]  #= Chỉnh mọi trọng số ngược gradient  #: Chỉnh cả hai lớp.
    return loss_qua
:::

# 5. Tự code: mạng neural của bạn
> Không thư viện nào ngoài NumPy. Đây là cột mốc lớn nhất của phase này.

:::code mang-tu-viet
:::

# 6. Trong AI: đọc chữ số viết tay
> Đúng thuật toán đó, trên ảnh thật.

:::chay doc_chu_so.py
import numpy as np
from sklearn.datasets import load_digits
X, y = load_digits(return_X_y=True)
X = X / 16  #: Độ sáng từ 0 tới 16, đưa về 0 tới 1.
r = np.random.default_rng(0)
tt = r.permutation(len(X))
a, b = tt[:1400], tt[1400:]  #: 1400 ảnh để train, phần còn lại để đo.
W1, b1 = r.normal(0, (2 / 64) ** 0.5, (64, 48)), np.zeros(48)  #: Lớp giữa: 64 điểm ảnh vào, 48 neuron.
W2, b2 = r.normal(0, (1 / 48) ** 0.5, (48, 10)), np.zeros(10)  #: Lớp cuối: 10 chữ số.
def xuoi(X):
    z = X @ W1 + b1
    h = np.maximum(z, 0)
    s = h @ W2 + b2  #: Điểm thô cho 10 chữ số.
    e = np.exp(s - s.max(1, keepdims=True))
    return z, h, e / e.sum(1, keepdims=True)  #: Trả cả `z` và `h`, vì lượt ngược cần dùng lại.
def dung(i):
    return (xuoi(X[i])[2].argmax(1) == y[i]).mean()
for epoch in range(1, 21):
    r.shuffle(a)  #: Mỗi epoch xáo lại thứ tự.
    for k in range(0, len(a), 32):
        i = a[k:k + 32]
        z, h, p = xuoi(X[i])
        d2 = p.copy()  #: δ₂ = (p − y)/n. Trừ 1 ở đúng ô của đáp án.
        d2[np.arange(len(i)), y[i]] -= 1
        d2 /= len(i)
        d1 = (d2 @ W2.T) * (z > 0)  #: δ₁: đi ngược qua `W2`, rồi chỉ cho qua những neuron đang mở.
        W2 -= 0.3 * h.T @ d2  #: Đầu vào của lớp nhân với δ của lớp.
        b2 -= 0.3 * d2.sum(0)
        W1 -= 0.3 * X[i].T @ d1
        b1 -= 0.3 * d1.sum(0)
    if epoch in (1, 5, 10, 20):
        print(f"epoch {epoch:2}: train {dung(a):.1%}, mới {dung(b):.1%}")
:::

# 7. Lỗi hay gặp
> Backprop sai mà loss vẫn giảm. Đó mới là chỗ nguy hiểm.

:::hoi loi-1 tay
Quên nhân với `(z1 > 0)` ở dòng tính δ1. Loss vẫn giảm. Làm sao phát hiện?
- [ ] Nhìn đồ thị loss, đường nào không mượt là có lỗi ở lượt ngược :: Nó vẫn đi xuống, chỉ chậm hơn mức có thể.
- [x] So gradient với máy đo ở vài trọng số :: Gradient check. Luôn làm một lần trước khi train thật. Nhiều người train cả tuần với backprop sai mà không biết.
- [ ] Đọc lại code nhiều lần :: Mắt rất dễ bỏ qua một phép nhân bị thiếu.
:::

:::hoi loi-2
Chỉnh W2 **trước** khi tính δ1. In ra gì?
```
W2, d2 = 2.0, 1.0
d1_dung = d2 * W2
W2 -= 0.5 * d2
d1_sai = d2 * W2
print(d1_dung, d1_sai)
```
- [ ] 2.0 2.0 :: W2 đã đổi ở giữa.
- [x] 2.0 1.5 :: Lượt ngược phải dùng trọng số của lượt xuôi. Tính hết gradient trước, rồi mới chỉnh tất cả cùng lúc. Đó là lý do PyTorch tách `backward()` và `step()`.
- [ ] 1.5 2.0 :: Ngược thứ tự.
:::

# 8. Bài tập
> Bài giữa là công cụ bạn sẽ dùng cho mọi mạng tự viết.

:::baitap lop-tuyen-tinh kiem-tra-gradient hoc-thuoc-mot-batch
:::

# 9. Kiểm tra
> Vẽ mạng ra giấy, viết shape cạnh mỗi mũi tên.

:::giaithich giai-thich
Kể lại một bước train mạng neural, từ lúc đưa dữ liệu vào tới lúc trọng số thay đổi.
- Đi xuôi qua các lớp, giữ lại giá trị trung gian, ra dự đoán và loss.
- Đi ngược từ loss, mỗi lớp nhận gradient từ lớp sau, tính gradient cho trọng số của mình và chuyển tiếp cho lớp trước.
- Sau khi có đủ gradient thì chỉnh mọi trọng số ngược hướng gradient.
- Lặp lại với batch khác.
:::

:::hoi kt-1 tay
W1 là (64, 48), batch 32 mẫu. δ1 có shape gì?
- [ ] (64, 48) :: Đó là shape của ∇W1.
- [x] (32, 48) :: Mỗi mẫu, mỗi neuron một con số. Rồi x.T (64, 32) @ δ1 (32, 48) ra (64, 48).
- [ ] (48,) :: Còn chiều của các mẫu.
:::
